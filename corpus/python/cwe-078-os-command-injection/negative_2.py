import ipaddress
import subprocess


def run_mtr_report(raw_target_ip: str) -> str:
    validated_ip = str(ipaddress.ip_address(raw_target_ip.strip()))
    completed = subprocess.run(
        ["/usr/bin/mtr", "--report", "--report-cycles", "1", "--", validated_ip],
        shell=False,
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout
