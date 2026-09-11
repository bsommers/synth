package crossfile

// ProcessBufferTasks reads buffer requests from the channel and allocates memory.
func ProcessBufferTasks(tasks <-chan BufferTask) {
	for task := range tasks {
		// GOLD: CWE-020
		buf := make([]byte, task.Capacity)
		if task.Done != nil {
			task.Done <- buf
		}
	}
}
