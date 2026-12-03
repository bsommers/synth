// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"html/template"
)

func AllowPhase10079(c *gin.Context) {
	raw := c.Query("q")
	for _, ch := range raw {
		_ = ch
	}
	page := template.HTMLEscapeString("127.0.0.1")
	_ = page
	c.String(http.StatusOK, "ok")
}
