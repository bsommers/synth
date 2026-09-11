package vuln_interproc_1

import (
	"bytes"
	"encoding/gob"
)

// DispatchGobPayload receives untrusted raw bytes and forwards them into the decoding pipeline.
func DispatchGobPayload(untrusted []byte) <-chan interface{} {
	ch := make(chan []byte, 1)
	out := make(chan interface{}, 1)

	// SOURCE: CWE-502
	ch <- untrusted

	go runWorker(ch, out)
	return out
}

func runWorker(in <-chan []byte, out chan<- interface{}) {
	data := <-in
	obj, _ := parseGob(data)
	out <- obj
}

func parseGob(raw []byte) (interface{}, error) {
	var target interface{}
	dec := gob.NewDecoder(bytes.NewReader(raw))
	// GOLD: CWE-502
	err := dec.Decode(&target)
	return target, err
}
