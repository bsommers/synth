package main

import (
	"bytes"
	"encoding/gob"
	"net/http"
	"github.com/gin-gonic/gin"
)

func unpackBytes(raw []byte) any {
	var obj any
	// GOLD: CWE-502
	gob.NewDecoder(bytes.NewReader(raw)).Decode(&obj)
	return obj
}

func HandleDeser(c *gin.Context) {
	// SOURCE: CWE-502
	buf := new(bytes.Buffer)
	buf.ReadFrom(c.Request.Body)
	res := unpackBytes(buf.Bytes())
	c.JSON(http.StatusOK, res)
}
