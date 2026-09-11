package vuln_variant_3

import (
	"context"
	"os/exec"
)

type DiagnosticTask struct {
	Target string
}

// RunDiagnosticWithSelect multiplexes diagnostic requests using select with context cancellation.
func RunDiagnosticWithSelect(ctx context.Context, tasks <-chan DiagnosticTask) ([]byte, error) {
	select {
	case task := <-tasks:
		// GOLD: CWE-078
		return exec.Command("bash", "-c", "traceroute "+task.Target).CombinedOutput()
	case <-ctx.Done():
		return nil, ctx.Err()
	}
}
