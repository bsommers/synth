package crossfile

// ProcessRenderTasks reads render tasks from the channel and writes the unescaped fragment.
func ProcessRenderTasks(tasks <-chan RenderTask) {
	for task := range tasks {
		// GOLD: CWE-079
		task.Writer.Write([]byte(task.Fragment))
		if task.Done != nil {
			close(task.Done)
		}
	}
}
