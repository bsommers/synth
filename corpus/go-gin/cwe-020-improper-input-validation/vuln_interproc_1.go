package main

import (
	"net"
	"net/http"
	"github.com/gin-gonic/gin"
)

func performConnect(port string) error {
	// GOLD: CWE-020
	conn, err := net.Dial("tcp", "127.0.0.1:"+port)
	if err == nil {
		conn.Close()
	}
	return err
}

func InterprocHandler(c *gin.Context) {
	// SOURCE: CWE-020
	rawPort := c.Query("port")
	if err := performConnect(rawPort); err == nil {
		c.String(http.StatusOK, "ok")
	}
}
