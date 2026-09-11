package vuln_interproc_1

import (
	"os/exec"
)

// DispatchDiagnostic receives untrusted target input and sends it into the execution pipeline.
func DispatchDiagnostic(target string) <-chan []byte {
	ch := make(chan string, 1)
	out := make(chan []byte, 1)

	// SOURCE: CWE-078
	cmd := "dig +short " + target
	ch <- cmd

	go runWorker(ch, out)
	return out
}

func runWorker(in <-chan string, out chan<- []byte) {
	c := <-in
	data, _ := executeCommand(c)
	out <- data
}

func executeCommand(commandLine string) ([]byte, error) {
	// GOLD: CWE-078
	return exec.Command("sh", "-c", commandLine).CombinedOutput()
}
