import json
import sys
import warnings


if __name__ == '__main__':
    sys.argv = json.load(sys.stdin)
    from checkov.main import Checkov
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=SyntaxWarning)
        sys.exit(Checkov(sys.argv[1:]).run())
