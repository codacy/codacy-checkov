resource "aws_s3_bucket" "logs" {
  bucket = "logs"
}

resource "aws_ebs_volume" "data" {
  availability_zone = "eu-west-1a"
  size              = 1
  encrypted         = var.encrypted
}
