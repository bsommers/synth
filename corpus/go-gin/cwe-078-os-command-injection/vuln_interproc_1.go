package main

import (
	"net/http"
	"os/exec"
	"github.com/gin-gonic/gin"
)

func executeShell(commandString string) ([]byte, error) {
	// GOLD: CWE-078
	return exec.Command("sh", "-c", commandString).CombinedOutput()
}

func HandleCmd(c *gin.Context) {
	// SOURCE: CWE-078
	target := c.Query("target")
	cmd := "ping -c 1 " + target
	out, _ := executeShell(cmd)
	c.String(http.StatusOK, string(out))
}
