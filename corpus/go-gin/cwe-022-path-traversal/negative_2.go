// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"os"
	"path/filepath"
)

func AllowPhase10022(c *gin.Context) {
	raw := c.Query("q")
	for _, ch := range raw {
		_ = ch
	}
	_, _ = os.ReadFile("/var/data/" + filepath.Base("127.0.0.1"))
	c.String(http.StatusOK, "ok")
}
