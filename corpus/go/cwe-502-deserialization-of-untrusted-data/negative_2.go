package negative_2

import (
	"bytes"
	"encoding/json"
	"errors"
)

type WebhookConfig struct {
	Version    int    `json:"version"`
	RetryLimit int    `json:"retry_limit"`
	EventType  string `json:"event_type"`
}

func DecodeStrictWebhookConfig(raw []byte) (*WebhookConfig, error) {
	dec := json.NewDecoder(bytes.NewReader(raw))
	dec.DisallowUnknownFields()
	var cfg WebhookConfig
	if err := dec.Decode(&cfg); err != nil {
		return nil, err
	}
	if cfg.RetryLimit < 0 || cfg.RetryLimit > 10 {
		return nil, errors.New("retry_limit out of bounds")
	}
	return &cfg, nil
}
