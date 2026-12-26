
#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TF_DIR="$ROOT_DIR/terraform/aws"
INVENTORY="$ROOT_DIR/ansible/inventory.ini"
SSH_KEY="$HOME/.ssh/devops_aws"

echo "[1/7] Checking prerequisites..."

for cmd in terraform ansible ansible-playbook aws; do
    command -v "$cmd" >/dev/null || {
        echo "Missing command: $cmd"
        exit 1
    }
done

if [[ ! -f "$SSH_KEY" ]]; then
    echo "SSH private key not found: $SSH_KEY"
    exit 1
fi

echo "[2/7] Initializing Terraform..."

terraform -chdir="$TF_DIR" init

echo "[3/7] Updating AWS infrastructure..."

terraform -chdir="$TF_DIR" apply

echo "[4/7] Retrieving IP addresses..."

EC2_IP="$(terraform -chdir="$TF_DIR" output -raw instance_public_ip)"
MY_IP="$(terraform -chdir="$TF_DIR" output -raw allowed_ssh_ip)"

echo "Allowed SSH IP: $MY_IP"
echo "EC2 public IP: $EC2_IP"

if [[ -z "$EC2_IP" ]]; then
    echo "EC2 public IP is empty."
    exit 1
fi

echo "[5/7] Generating Ansible inventory..."

mkdir -p "$ROOT_DIR/ansible"

cat > "$INVENTORY" <<EOF
[web]
$EC2_IP ansible_user=ubuntu ansible_ssh_private_key_file=$SSH_KEY ansible_ssh_common_args='-o StrictHostKeyChecking=accept-new' ansible_python_interpreter=/usr/bin/python3.12
EOF

echo "[6/7] Waiting for EC2 connectivity..."

cd "$ROOT_DIR"

ansible web -i "$INVENTORY" \
    -m ansible.builtin.wait_for_connection \
    -a "timeout=300 sleep=10 connect_timeout=5"

echo "[7/7] Verifying Ansible connectivity..."

ansible web -i "$INVENTORY" -m ping

echo "======================================"
echo "Infrastructure is ready."
echo "EC2 IP: $EC2_IP"
echo "SSH CIDR: $MY_IP"
echo "======================================"
