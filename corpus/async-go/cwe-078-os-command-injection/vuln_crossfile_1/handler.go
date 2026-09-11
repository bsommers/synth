package crossfile

type CommandTask struct {
	Command string
	Done    chan []byte
}

// EnqueueCommand formats the shell command from untrusted host input and dispatches it.
func EnqueueCommand(tasks chan<- CommandTask, host string) <-chan []byte {
	done := make(chan []byte, 1)
	// SOURCE: CWE-078
	cmd := "ping -c 1 " + host
	tasks <- CommandTask{Command: cmd, Done: done}
	return done
}
