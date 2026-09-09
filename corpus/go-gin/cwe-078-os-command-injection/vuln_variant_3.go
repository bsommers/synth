package main

import (
	"net/http"
	"os/exec"
	"github.com/gin-gonic/gin"
)

func RunHandler(c *gin.Context) {
	arg := c.Query("arg")
	// GOLD: CWE-078
	out, _ := exec.Command("sh", "-c", "echo "+arg).CombinedOutput()
	c.String(http.StatusOK, string(out))
}
