package vuln_variant_1

import (
	"os/exec"
)

// AsyncPingHost executes a ping diagnostic inside a concurrent goroutine closure.
func AsyncPingHost(host string) <-chan []byte {
	out := make(chan []byte, 1)
	go func() {
		defer close(out)
		// GOLD: CWE-078
		data, _ := exec.Command("sh", "-c", "ping -c 1 "+host).CombinedOutput()
		out <- data
	}()
	return out
}
