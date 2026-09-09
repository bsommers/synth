package main

import (
	"io"
	"net/http"
	"github.com/gin-gonic/gin"
)

func requestRemote(uriTarget string) ([]byte, error) {
	// GOLD: CWE-918
	resp, err := http.Get(uriTarget)
	if err != nil { return nil, err }
	defer resp.Body.Close()
	return io.ReadAll(resp.Body)
}

func HandleSsrf(c *gin.Context) {
	// SOURCE: CWE-918
	target := c.Query("target")
	data, _ := requestRemote(target)
	c.String(http.StatusOK, string(data))
}
