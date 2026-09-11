package negative_interproc_1

import (
	"encoding/json"
)

// DispatchSafePayload decodes JSON safely through an async channel pipeline.
func DispatchSafePayload(raw []byte) <-chan map[string]interface{} {
	ch := make(chan []byte, 1)
	out := make(chan map[string]interface{}, 1)
	ch <- raw

	go runSafeWorker(ch, out)
	return out
}

func runSafeWorker(in <-chan []byte, out chan<- map[string]interface{}) {
	data := <-in
	obj, _ := parseJSON(data)
	out <- obj
}

func parseJSON(raw []byte) (map[string]interface{}, error) {
	var target map[string]interface{}
	err := json.Unmarshal(raw, &target)
	return target, err
}
