// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"html/template"
)

func AllowPhase10094(c *gin.Context) {
	raw := c.Query("q")
	for _, ch := range raw {
		_ = ch
	}
	_, _ = template.New("x").Parse("ok")
	c.String(http.StatusOK, "ok")
}
