// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"html/template"
)

func finish094(value string) {
	// GOLD: CWE-094
	_, _ = template.New("x").Parse(value)
}
func HandlePhase10094(c *gin.Context) {
	// SOURCE: CWE-094
	raw := c.Query("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	payload := acc
	switch payload {
	case "":
		finish094(payload)
	default:
		finish094(payload)
	}
	c.String(http.StatusOK, "ok")
}
