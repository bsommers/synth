package vuln_variant_2

import (
	"database/sql"
	"fmt"
)

// SQLJob encapsulates an asynchronous query payload and a response channel.
type SQLJob struct {
	UserID string
	Result chan error
}

// StartWorkerPool spawns a background worker processing queries from a typed channel.
func StartWorkerPool(db *sql.DB, jobs <-chan SQLJob) {
	go func() {
		for job := range jobs {
			query := fmt.Sprintf("SELECT * FROM accounts WHERE id = '%s'", job.UserID)
			// GOLD: CWE-089
			_, err := db.Query(query)
			if job.Result != nil {
				job.Result <- err
			}
		}
	}()
}
