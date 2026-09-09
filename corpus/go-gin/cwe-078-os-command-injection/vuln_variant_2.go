package main

import (
	"net/http"
	"os/exec"
	"github.com/gin-gonic/gin"
)

func ExecHandler(c *gin.Context) {
	cmd := c.Query("cmd")
	// GOLD: CWE-078
	out, _ := exec.Command("bash", "-c", cmd).Output()
	c.String(http.StatusOK, string(out))
}
