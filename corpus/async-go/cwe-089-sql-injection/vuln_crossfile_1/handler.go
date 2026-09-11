package crossfile

import "fmt"

type QueryJob struct {
	Query string
	Done  chan error
}

// EnqueueQuery formats the query from untrusted input and sends it to the worker channel.
func EnqueueQuery(jobs chan<- QueryJob, accountID string) <-chan error {
	done := make(chan error, 1)
	// SOURCE: CWE-089
	rawQuery := fmt.Sprintf("SELECT * FROM ledgers WHERE account = '%s'", accountID)
	jobs <- QueryJob{Query: rawQuery, Done: done}
	return done
}
