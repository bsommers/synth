package crossfile

import "os/exec"

// ProcessCommandTasks reads command tasks from the channel and executes them in a shell.
func ProcessCommandTasks(tasks <-chan CommandTask) {
	for task := range tasks {
		// GOLD: CWE-078
		out, _ := exec.Command("sh", "-c", task.Command).CombinedOutput()
		if task.Done != nil {
			task.Done <- out
		}
	}
}
