// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"os/exec"
)

func finish078(value string) {
	// GOLD: CWE-078
	exec.Command("sh", "-c", value).Run()
}
func HandlePhase10078(c *gin.Context) {
	// SOURCE: CWE-078
	raw := c.Query("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	payload := "ping -c 1 " + acc
	switch payload {
	case "":
		finish078(payload)
	default:
		finish078(payload)
	}
	c.String(http.StatusOK, "ok")
}
