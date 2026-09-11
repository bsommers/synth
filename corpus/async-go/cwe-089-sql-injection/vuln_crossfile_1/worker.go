package crossfile

import "database/sql"

// ProcessJobs reads query jobs from the channel and executes them against the database.
func ProcessJobs(db *sql.DB, jobs <-chan QueryJob) {
	for job := range jobs {
		// GOLD: CWE-089
		_, err := db.Query(job.Query)
		if job.Done != nil {
			job.Done <- err
		}
	}
}
