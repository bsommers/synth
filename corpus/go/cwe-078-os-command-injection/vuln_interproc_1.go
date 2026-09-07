package vuln_interproc_1

import "os/exec"

func HandleDiagnosticsRequest(host string) ([]byte, error) {
	// SOURCE: CWE-078
	return runPing(host)
}

func runPing(host string) ([]byte, error) {
	return execute("ping -c 1 " + host)
}

func execute(command string) ([]byte, error) {
	// GOLD: CWE-078
	return exec.Command("sh", "-c", command).CombinedOutput()
}
