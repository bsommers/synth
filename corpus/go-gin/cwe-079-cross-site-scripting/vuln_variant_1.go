package main

import (
	"github.com/gin-gonic/gin"
)

func GreetHandler(c *gin.Context) {
	name := c.DefaultQuery("name", "Guest")
	c.Header("Content-Type", "text/html")
	// GOLD: CWE-079
	c.Writer.WriteString("<h1>Hello " + name + "</h1>")
}
