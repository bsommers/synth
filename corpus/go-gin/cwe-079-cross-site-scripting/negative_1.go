package main

import (
	"html"
	"github.com/gin-gonic/gin"
)

func SafeGreetHandler(c *gin.Context) {
	name := c.DefaultQuery("name", "Guest")
	c.Header("Content-Type", "text/html")
	safeName := html.EscapeString(name)
	c.Writer.WriteString("<h1>Hello " + safeName + "</h1>")
}
