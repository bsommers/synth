# Terraform Security Group with Unrestricted Ingress (0.0.0.0/0 on SSH Port 22)
resource "aws_security_group" "allow_ssh" {
  name        = "allow_ssh_all"
  description = "Allow inbound SSH traffic from the entire Internet"

  ingress {
    description = "SSH from anywhere"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    # Insecure open ingress CIDR block
    # GOLD: CWE-276
    cidr_blocks = ["0.0.0.0/0"]
  }
}
