package vuln_variant_1

import (
	"bytes"
	"encoding/gob"
)

// AsyncDecodeSession decodes untrusted binary gob data in a concurrent goroutine closure.
func AsyncDecodeSession(payload []byte) <-chan map[string]interface{} {
	out := make(chan map[string]interface{}, 1)
	go func() {
		defer close(out)
		var res map[string]interface{}
		dec := gob.NewDecoder(bytes.NewReader(payload))
		// GOLD: CWE-502
		_ = dec.Decode(&res)
		out <- res
	}()
	return out
}
