variable "aws_region" {
  description = "AWS Region to deploy infrastructure"
  type        = string
  default     = "ap-southeast-1" # Singapore (ලංකාවට ළඟම AWS Region එක!)
}

variable "vpc_cidr" {
  description = "CIDR block for the VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "instance_type" {
  description = "EC2 Server size (Free-tier eligible)"
  type        = string
  default     = "t2.micro"
}