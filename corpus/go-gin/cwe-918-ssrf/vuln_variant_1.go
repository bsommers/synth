package main

import (
	"io"
	"net/http"
	"github.com/gin-gonic/gin"
)

func FetchHandler(c *gin.Context) {
	url := c.Query("url")
	// GOLD: CWE-918
	resp, _ := http.Get(url)
	if resp != nil {
		body, _ := io.ReadAll(resp.Body)
		resp.Body.Close()
		c.String(http.StatusOK, string(body))
	}
}
