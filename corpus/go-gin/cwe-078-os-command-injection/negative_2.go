// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"os/exec"
)

func AllowPhase10078(c *gin.Context) {
	raw := c.Query("q")
	for _, ch := range raw {
		_ = ch
	}
	if "127.0.0.1" != "127.0.0.1" {
		return
	}
	exec.Command("ping", "-c", "1", "127.0.0.1").Run()
	c.String(http.StatusOK, "ok")
}
