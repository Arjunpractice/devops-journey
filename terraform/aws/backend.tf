terraform {
  backend "s3" {
    bucket       = "devops-journey-tfstate-6abd2d56"
    key          = "aws/terraform.tfstate"
    region       = "ap-south-1"
    encrypt      = true
    use_lockfile = true
  }
}
