package crossfile

func HandleDiagnosticsRequest(host string) ([]byte, error) {
	command := "ping -c 1 " + host
	return Execute(command)
}
