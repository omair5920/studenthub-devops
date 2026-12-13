output "network_name" {
  description = "Created Docker network"
  value       = docker_network.student_network.name
}

output "volume_name" {
  description = "Created Docker volume"
  value       = docker_volume.student_volume.name
}