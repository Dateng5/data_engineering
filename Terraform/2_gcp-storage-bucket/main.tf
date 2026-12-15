terraform {
  required_version = ">= 1.0"

  required_providers {
    google = {
      source = "hashicorp/google"
    }
  }
}

variable "project_id" {
  type        = string
  description = "Google Cloud project ID"
}

variable "region" {
  type        = string
  description = "Google Cloud region"
}

provider "google" {
  project = var.project_id
  region  = var.region
}

resource "google_storage_bucket" "data_lake" {
  name          = "de-zoomcamp-2027-example-12345"
  location      = "EU"
  storage_class = "STANDARD"

  uniform_bucket_level_access = true
}

output "bucket_name" {
  value = google_storage_bucket.data_lake.name
}