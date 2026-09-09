package main

import (
	"net"
	"net/http"
	"github.com/gin-gonic/gin"
)

func ConnectHandler(c *gin.Context) {
	port := c.Query("port")
	// GOLD: CWE-020
	conn, err := net.Dial("tcp", "127.0.0.1:"+port)
	if err == nil {
		conn.Close()
		c.String(http.StatusOK, "connected")
	}
}
