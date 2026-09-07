package crossfile

func HandleDiagnosticsRequest(host string) ([]byte, error) {
	// SOURCE: CWE-078
	command := "ping -c 1 " + host
	return Execute(command)
}
