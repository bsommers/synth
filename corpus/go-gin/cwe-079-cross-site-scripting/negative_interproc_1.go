package main

import (
	"html"
	"github.com/gin-gonic/gin"
)

func sendHtmlResponse(c *gin.Context, htmlPayload string) {
	c.Header("Content-Type", "text/html")
	c.Writer.WriteString(htmlPayload)
}

func sanitizeAndRender(c *gin.Context, rawText string) {
	escaped := html.EscapeString(rawText)
	sendHtmlResponse(c, "<b>Results for: "+escaped+"</b>")
}

func HandleSafeXss(c *gin.Context) {
	sanitizeAndRender(c, c.Query("q"))
}
