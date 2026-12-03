// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"os"
	"path/filepath"
)

func AllowPhase10434(c *gin.Context) {
	raw := c.Query("q")
	for _, ch := range raw {
		_ = ch
	}
	_ = os.WriteFile("/var/uploads/"+filepath.Base("127.0.0.1"), []byte("x"), 0644)
	c.String(http.StatusOK, "ok")
}
