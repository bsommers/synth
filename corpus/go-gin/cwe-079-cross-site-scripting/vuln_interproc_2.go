// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"html/template"
)

func finish079(value string) {
	// GOLD: CWE-079
	page := template.HTML(value)
}
func HandlePhase10079(c *gin.Context) {
	// SOURCE: CWE-079
	raw := c.Query("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	payload := "<div>" + acc + "</div>"
	switch payload {
	case "":
		finish079(payload)
	default:
		finish079(payload)
	}
	c.String(http.StatusOK, "ok")
}
