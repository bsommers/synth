package main

import (
	"io"
	"net/http"
	"github.com/gin-gonic/gin"
)

func ProxyHandler(c *gin.Context) {
	endpoint := c.DefaultQuery("endpoint", "http://example.com")
	// GOLD: CWE-918
	resp, _ := http.Get(endpoint)
	if resp != nil {
		body, _ := io.ReadAll(resp.Body)
		resp.Body.Close()
		c.String(http.StatusOK, string(body))
	}
}
