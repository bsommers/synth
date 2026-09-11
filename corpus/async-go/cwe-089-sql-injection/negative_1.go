package negative_1

import (
	"database/sql"
)

type SafeSQLJob struct {
	UserID string
	Result chan error
}

// StartSafeWorkerPool executes queries via parameterized placeholders over a typed channel.
func StartSafeWorkerPool(db *sql.DB, jobs <-chan SafeSQLJob) {
	go func() {
		for job := range jobs {
			_, err := db.Query("SELECT * FROM users WHERE id = ?", job.UserID)
			if job.Result != nil {
				job.Result <- err
			}
		}
	}()
}
