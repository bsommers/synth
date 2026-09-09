package main

import (
	"net/http"
	"os/exec"
	"github.com/gin-gonic/gin"
)

func PingHandler(c *gin.Context) {
	host := c.DefaultQuery("host", "127.0.0.1")
	// GOLD: CWE-078
	out, _ := exec.Command("sh", "-c", "ping -c 1 "+host).CombinedOutput()
	c.String(http.StatusOK, string(out))
}
