package main

import (
	"github.com/gin-gonic/gin"
)

func ViewHandler(c *gin.Context) {
	comment := c.Query("comment")
	c.Header("Content-Type", "text/html")
	// GOLD: CWE-079
	c.Writer.WriteString("<p>" + comment + "</p>")
}
