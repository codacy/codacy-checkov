import os
import re
import sys
import json
import yaml
import jsonpickle
from subprocess import Popen, PIPE
import signal
from contextlib import contextmanager
import traceback


CHECKOV_LAUNCHER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'checkov_launcher.py')

checkovProcess = None


def onTimeout(signum, frame):
    if checkovProcess is not None:
        checkovProcess.kill()
    sys.exit(2)


@contextmanager
def timeout(time):
    # Register a function to raise a TimeoutError on the signal.
    signal.signal(signal.SIGALRM, onTimeout)
    # Schedule the signal to be sent after ``time``.
    signal.alarm(time)
    yield


DEFAULT_TIMEOUT = 15 * 60


def getTimeout(timeoutString):
    if not timeoutString.isdigit():
        return DEFAULT_TIMEOUT
    return int(timeoutString)


class Result:
    def __init__(self, filename, message, patternId, line):
        self.filename = filename
        self.message = message
        self.patternId = patternId
        self.line = line


class Configuration:
    def __init__(self, rules, files):
        self.rules = rules
        self.files = files


def toJson(obj):
    return jsonpickle.encode(obj, unpicklable=False, keys=True)


def readJsonFile(path):
    with open(path, 'r') as file:
        res = json.loads(file.read())
    return res


CHECKOV_CONFIG_FILES = ['.checkov.yaml', '.checkov.yml']


def findCheckovConfigFile(srcDir):
    for name in CHECKOV_CONFIG_FILES:
        path = os.path.join(srcDir, name)
        if os.path.isfile(path):
            return path
    return None


YAML_FRAMEWORKS = ['kubernetes', 'cloudformation', 'openapi', 'ansible', 'argo_workflows']
JSON_FRAMEWORKS = ['kubernetes', 'cloudformation', 'openapi', 'arm', 'terraform_plan', 'terraform_json']

FRAMEWORKS_BY_EXTENSION = {
    '.tf': ['terraform'],
    '.hcl': ['terraform'],
    '.json': JSON_FRAMEWORKS,
    '.yaml': YAML_FRAMEWORKS,
    '.yml': YAML_FRAMEWORKS,
    '.template': ['cloudformation'],
    '.bicep': ['bicep'],
}

FRAMEWORKS_BY_FILE_NAME = {
    'Chart.yaml': ['helm'],
    'kustomization.yaml': ['kustomize'],
    'kustomization.yml': ['kustomize'],
    'serverless.yml': ['serverless'],
    'serverless.yaml': ['serverless'],
    'bitbucket-pipelines.yml': ['bitbucket_pipelines'],
    'bitbucket-pipelines.yaml': ['bitbucket_pipelines'],
    'azure-pipelines.yml': ['azure_pipelines'],
    'azure-pipelines.yaml': ['azure_pipelines'],
}

DOCKERFILE_NAME = re.compile(r"^(?:.+\.)?[Dd]ockerfile(?:\..+)?$(?<!\.[Dd]ockerignore)")


def frameworksForFile(path):
    name = os.path.basename(path)
    extension = os.path.splitext(name)[1]
    frameworks = FRAMEWORKS_BY_FILE_NAME.get(name, []) + FRAMEWORKS_BY_EXTENSION.get(extension, [])
    if DOCKERFILE_NAME.fullmatch(name):
        frameworks = frameworks + ['dockerfile']
    if name.endswith('.tf.json'):
        frameworks = frameworks + ['terraform']
    normalized = '/' + os.path.normpath(path).replace(os.sep, '/').lstrip('/')
    if extension in ('.yml', '.yaml'):
        if '/.github/workflows/' in normalized:
            frameworks = frameworks + ['github_actions']
        if '/.circleci/' in normalized:
            frameworks = frameworks + ['circleci_pipelines']
        if name.endswith(('.gitlab-ci.yml', '.gitlab-ci.yaml')):
            frameworks = frameworks + ['gitlab_ci']
    return frameworks


def listFiles(srcDir):
    for root, dirs, files in os.walk(srcDir):
        dirs[:] = [d for d in dirs if d != '.git']
        for name in files:
            yield os.path.relpath(os.path.join(root, name), srcDir)


def secretsEnabled(rules):
    patternIds = rules[1].split(',') if rules[1] else []
    return patternIds == [] or any(p.startswith('CKV_SECRET_') for p in patternIds)


def selectFrameworks(files, rules):
    frameworks = []
    for f in files:
        for framework in frameworksForFile(f):
            if framework not in frameworks:
                frameworks.append(framework)
    if secretsEnabled(rules):
        frameworks.append('secrets')
    return frameworks


def readCheckovConfig(configFile):
    with open(configFile, 'r', encoding='utf-8') as file:
        try:
            checkovConfig = yaml.safe_load(file)
        except yaml.YAMLError:
            return {}
    return checkovConfig if isinstance(checkovConfig, dict) else {}


def configFileSetsFrameworks(configFile):
    checkovConfig = readCheckovConfig(configFile)
    return any(key in checkovConfig for key in ('framework', 'skip-framework'))


def configuredFrameworks(checkovConfig, key):
    value = checkovConfig.get(key)
    if value is None:
        return None
    values = value if isinstance(value, list) else [value]
    return [f.strip() for v in values for f in str(v).split(',')]


def configFileEnablesHelm(configFile):
    checkovConfig = readCheckovConfig(configFile)
    frameworks = configuredFrameworks(checkovConfig, 'framework')
    skipped = configuredFrameworks(checkovConfig, 'skip-framework') or []
    return (frameworks is None or 'all' in frameworks or 'helm' in frameworks) and 'helm' not in skipped


TERRAFORM_EXTENSIONS = ('.tf', '.hcl')


def terraformSiblings(srcDir, path):
    directory = os.path.dirname(path)
    try:
        names = sorted(os.listdir(os.path.join(srcDir, directory)))
    except OSError:
        return []
    return [os.path.join(directory, name) for name in names
            if name.endswith(TERRAFORM_EXTENSIONS) and os.path.isfile(os.path.join(srcDir, directory, name))]


# Checkov links Terraform blocks only within a directory, so a file's results need the rest of its directory.
def withContext(files, srcDir):
    allFiles = list(files)
    seen = set(files)
    for f in files:
        if f.endswith(TERRAFORM_EXTENSIONS):
            for sibling in terraformSiblings(srcDir, f):
                if sibling not in seen:
                    seen.add(sibling)
                    allFiles.append(sibling)
    return allFiles


def chartDirectory(srcDir, path):
    directory = os.path.dirname(path)
    while True:
        if os.path.isfile(os.path.join(srcDir, directory, 'Chart.yaml')):
            return directory
        parent = os.path.dirname(directory)
        if parent == directory:
            return None
        directory = parent


def chartDirectories(srcDir, files):
    charts = []
    for f in files:
        chart = chartDirectory(srcDir, f)
        if chart is not None and chart not in charts:
            charts.append(chart)
    return charts


def helmChecksEnabled(rules):
    patternIds = rules[1].split(',') if rules[1] else []
    return patternIds == [] or any(p.startswith(('CKV_K8S_', 'CKV2_K8S_')) for p in patternIds)


def launchCheckov(args, srcDir):
    processEnv = os.environ.copy()
    processEnv["http_proxy"] = "http://127.0.0.1"
    processEnv["https_proxy"] = "https://127.0.0.1"
    processEnv["LOG_LEVEL"] = "INFO"
    processEnv["RENDER_EDGES_DUPLICATE_ITER_COUNT"] = "10"
    processEnv.setdefault("CHECKOV_PARALLELIZATION_TYPE", "none")

    global checkovProcess
    checkovProcess = Popen([sys.executable, CHECKOV_LAUNCHER], stdin=PIPE, stdout=PIPE, cwd=srcDir, env=processEnv)

    stdout = checkovProcess.communicate(json.dumps(args).encode('utf-8'))[0]

    if len(stdout) == 0:
        raise RuntimeError(f"Checkov exited with code {checkovProcess.returncode} without output")
    return json.loads(stdout.decode('utf-8'))


def toResults(reports, directory=''):
    # Checkov can either return a single report or a list of reports
    # for every "check_type" ("kubernetes", "serverless", etc.)
    # When it returns a root report we wrap it in a list
    if isinstance(reports, dict):
        reports = [reports]

    res = []

    for report in reports:
        if 'results' in report: # when Checkov finds no resources it returns only a summary, without 'results'
            failed_checks = report['results']['failed_checks']
            for failed_check in failed_checks:
                filename = os.path.normpath(os.path.join(directory, failed_check['repo_file_path'].lstrip('/')))
                res.append(Result(
                    filename, failed_check['check_name'], failed_check['check_id'], failed_check['file_line_range'][0]))
        else:
            print("Checkov found no resources to scan", file=sys.stderr)
    return res


def runCheckov(config, srcDir):
    checkov_config = findCheckovConfigFile(srcDir)
    config_file_opts = ['--config-file', checkov_config] if checkov_config else []

    # If rules are specified, it's because the tool is relying on the UI patterns. If not, it's using the configuration file
    if config.rules != [] and config.rules[1] == '' and config_file_opts != []: #if rules are empty but there's a config file
        command = ['checkov', '-o', 'json', '--quiet', '--skip-download'] + config_file_opts
        rules = ['-c', '']
        if configFileSetsFrameworks(checkov_config):
            frameworks = None
        else:
            frameworks = selectFrameworks(config.files or listFiles(srcDir), rules)
    else: # if there are rules
        command = ['checkov', '-o', 'json', '--quiet', '--skip-download'] + config.rules
        rules = config.rules
        frameworks = selectFrameworks(config.files or listFiles(srcDir), rules)

    if not config.files:
        if frameworks == []:
            return []
        framework_opts = ['--framework', ','.join(frameworks)] if frameworks is not None else []
        return toResults(launchCheckov(command + framework_opts + ['-d', '.'], srcDir))

    files = [os.path.normpath(f) for f in config.files]

    # With --file, Checkov's Helm runner reports wrong paths, so charts are scanned as directories.
    helmEnabled = configFileEnablesHelm(checkov_config) if frameworks is None else helmChecksEnabled(rules)
    charts = chartDirectories(srcDir, files) if helmEnabled else []
    if frameworks is not None:
        frameworks = [f for f in frameworks if f != 'helm']

    results = []
    if frameworks != []:
        framework_opts = ['--framework', ','.join(frameworks)] if frameworks is not None else []
        file_opts = [opt for f in withContext(files, srcDir) for opt in ['-f', f]]
        results += toResults(launchCheckov(command + framework_opts + file_opts, srcDir))
    for chart in charts:
        results += toResults(launchCheckov(command + ['--framework', 'helm', '-d', chart or '.'], srcDir), chart)

    requested = set(files)
    return [r for r in results if r.filename in requested]


def readConfiguration(configFile):
    try:
        configuration = readJsonFile(configFile)
    except:
        configuration = {}
    files = configuration.get('files') or []
    tools = [t for t in configuration.get('tools') or []
             if t.get('name') == 'checkov']
    if tools and 'patterns' in tools[0]:
        checkov = tools[0]
        rules = ['-c', ','.join([p['patternId']
                                 for p in checkov.get('patterns') or []])]
    else:
        rules = ['-c', '']

    return Configuration(rules, files)


def runTool(configFile, srcDir):
    config = readConfiguration(configFile)
    return runCheckov(config, srcDir)


def resultsToJson(results):
    return os.linesep.join([toJson(res) for res in results])


if __name__ == '__main__':
    with timeout(getTimeout(os.environ.get('TIMEOUT_SECONDS') or '')):
        try:
            results = runTool("/.codacyrc", "/src") 
            print(resultsToJson(results))
        except Exception:
            traceback.print_exc()
            sys.exit(1)
