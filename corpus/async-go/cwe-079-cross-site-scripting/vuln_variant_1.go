package vuln_variant_1

import (
	"fmt"
	"net/http"
)

// AsyncRenderGreeting renders unescaped HTML asynchronously in a goroutine closure.
func AsyncRenderGreeting(w http.ResponseWriter, username string) <-chan struct{} {
	done := make(chan struct{})
	go func() {
		defer close(done)
		// GOLD: CWE-079
		fmt.Fprintf(w, "<h1>Welcome, %s</h1>", username)
	}()
	return done
}
