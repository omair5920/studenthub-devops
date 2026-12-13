variable "network_name" {
  description = "Docker network for StudentHub"
  type        = string
  default     = "studenthub-network"
}

variable "volume_name" {
  description = "Docker volume for student database storage"
  type        = string
  default     = "studenthub-data"
}