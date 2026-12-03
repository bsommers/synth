// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"os"
	"path/filepath"
)

func finish022(value string) {
	// GOLD: CWE-022
	_, _ = os.ReadFile(value)
}
func HandlePhase10022(c *gin.Context) {
	// SOURCE: CWE-022
	raw := c.Query("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	payload := "/var/data/" + acc
	switch payload {
	case "":
		finish022(payload)
	default:
		finish022(payload)
	}
	c.String(http.StatusOK, "ok")
}
