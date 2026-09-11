# Safe Terraform Security Group: Ingress restricted strictly to corporate bastion subnet
resource "aws_security_group" "bastion_ssh" {
  name        = "allow_ssh_bastion"
  description = "Allow inbound SSH strictly from internal bastion"

  ingress {
    description = "SSH from corporate bastion"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.0.1.50/32"]
  }
}
