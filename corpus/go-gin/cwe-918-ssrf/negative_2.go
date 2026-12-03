// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
)

func AllowPhase10918(c *gin.Context) {
	raw := c.Query("q")
	for _, ch := range raw {
		_ = ch
	}
	_, _ = http.Get("https://example.test/health")
	c.String(http.StatusOK, "ok")
}
