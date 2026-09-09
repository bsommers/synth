package main

import (
	"net"
	"net/http"
	"os/exec"
	"github.com/gin-gonic/gin"
)

func SafePingHandler(c *gin.Context) {
	host := c.Query("host")
	ip := net.ParseIP(host)
	if ip == nil {
		c.String(http.StatusBadRequest, "invalid ip")
		return
	}
	out, _ := exec.Command("ping", "-c", "1", ip.String()).CombinedOutput()
	c.String(http.StatusOK, string(out))
}
