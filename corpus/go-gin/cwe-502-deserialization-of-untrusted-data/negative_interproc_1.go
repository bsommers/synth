package main

import (
	"encoding/json"
	"errors"
	"net/http"
	"strings"
	"github.com/gin-gonic/gin"
)

func unpackBytes(raw string) (map[string]any, error) {
	var m map[string]any
	err := json.Unmarshal([]byte(raw), &m)
	return m, err
}

func decodeAndParse(text string) (map[string]any, error) {
	if !strings.HasPrefix(strings.TrimSpace(text), "{") {
		return nil, errors.New("not json")
	}
	return unpackBytes(text)
}

func HandleSafeDeser(c *gin.Context) {
	m, err := decodeAndParse(c.Query("data"))
	if err != nil {
		c.String(http.StatusBadRequest, "invalid")
	} else {
		c.JSON(http.StatusOK, m)
	}
}
