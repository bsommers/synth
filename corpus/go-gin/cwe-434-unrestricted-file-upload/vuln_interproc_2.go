// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"os"
	"path/filepath"
)

func finish434(value string) {
	// GOLD: CWE-434
	_ = os.WriteFile(value, []byte("x"), 0644)
}
func HandlePhase10434(c *gin.Context) {
	// SOURCE: CWE-434
	raw := c.Query("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	payload := acc
	switch payload {
	case "":
		finish434(payload)
	default:
		finish434(payload)
	}
	c.String(http.StatusOK, "ok")
}
