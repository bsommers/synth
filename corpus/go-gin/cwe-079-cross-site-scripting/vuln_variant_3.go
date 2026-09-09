package main

import (
	"github.com/gin-gonic/gin"
)

func RawEchoHandler(c *gin.Context) {
	msg := c.Query("msg")
	c.Header("Content-Type", "text/html")
	// GOLD: CWE-079
	c.Writer.WriteString("<div>" + msg + "</div>")
}
