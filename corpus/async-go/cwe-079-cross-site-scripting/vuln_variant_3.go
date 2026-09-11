package vuln_variant_3

import (
	"context"
	"fmt"
	"io"
)

type StatusTask struct {
	Status string
	Writer io.Writer
}

// RenderStatusWithSelect consumes status rendering tasks via select.
func RenderStatusWithSelect(ctx context.Context, tasks <-chan StatusTask) error {
	select {
	case task := <-tasks:
		// GOLD: CWE-079
		_, err := fmt.Fprintf(task.Writer, "<span>Status: %s</span>", task.Status)
		return err
	case <-ctx.Done():
		return ctx.Err()
	}
}
