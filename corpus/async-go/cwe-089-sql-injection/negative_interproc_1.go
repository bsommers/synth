package negative_interproc_1

import (
	"database/sql"
	"errors"
	"strconv"
)

// DispatchSafeProfileQuery coerces the input to an integer before sending through the channel pipeline.
func DispatchSafeProfileQuery(db *sql.DB, userID string) (<-chan error, error) {
	numericID, err := strconv.Atoi(userID)
	if err != nil {
		return nil, errors.New("invalid user ID")
	}

	ch := make(chan int, 1)
	errChan := make(chan error, 1)
	ch <- numericID

	go runSafeWorker(db, ch, errChan)
	return errChan, nil
}

func runSafeWorker(db *sql.DB, in <-chan int, out chan<- error) {
	id := <-in
	out <- executeSafeQuery(db, id)
}

func executeSafeQuery(db *sql.DB, id int) error {
	_, err := db.Query("SELECT * FROM profiles WHERE id = ?", id)
	return err
}
