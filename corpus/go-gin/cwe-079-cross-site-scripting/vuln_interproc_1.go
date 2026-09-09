package main

import (
	"github.com/gin-gonic/gin"
)

func sendHtmlResponse(c *gin.Context, htmlPayload string) {
	c.Header("Content-Type", "text/html")
	// GOLD: CWE-079
	c.Writer.WriteString(htmlPayload)
}

func HandleXss(c *gin.Context) {
	// SOURCE: CWE-079
	q := c.Query("q")
	body := "<b>Results for: " + q + "</b>"
	sendHtmlResponse(c, body)
}
