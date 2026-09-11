package main

import (
	"io"
	"net/http"
	"net/url"
	"github.com/gin-gonic/gin"
)

var allowedHosts = map[string]bool{"api.example.com": true, "weather.example.com": true}

func SafeFetchHandler(c *gin.Context) {
	u, err := url.Parse(c.Query("url"))
	if err == nil && u.Scheme == "https" && allowedHosts[u.Hostname()] {
		resp, _ := http.Get(u.String())
		if resp != nil {
			body, _ := io.ReadAll(resp.Body)
			resp.Body.Close()
			c.String(http.StatusOK, string(body))
			return
		}
	}
	c.String(http.StatusForbidden, "forbidden")
}
