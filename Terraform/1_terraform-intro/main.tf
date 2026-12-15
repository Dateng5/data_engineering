terraform {
  required_version = ">= 1.0"
}

variable "environment" {
  type        = string
  description = "Environment name"
}

variable "region" {
  type        = string
  description = "Cloud region"
}

output "environment_name" {
  value = var.environment
}

output "selected_region" {
  value = var.region
}