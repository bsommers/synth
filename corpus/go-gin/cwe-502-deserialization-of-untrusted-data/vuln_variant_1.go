package main

import (
	"bytes"
	"encoding/base64"
	"encoding/gob"
	"net/http"
	"github.com/gin-gonic/gin"
)

func LoadHandler(c *gin.Context) {
	raw := c.Query("data")
	decoded, _ := base64.StdEncoding.DecodeString(raw)
	var obj any
	// GOLD: CWE-502
	gob.NewDecoder(bytes.NewReader(decoded)).Decode(&obj)
	c.JSON(http.StatusOK, obj)
}
