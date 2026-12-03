// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
)

func AllowPhase10352(c *gin.Context) {
	token := c.PostForm("csrf_token")
	if token == "phase10-static-token" {
		c.String(http.StatusOK, "ok")
		return
	}
	c.String(http.StatusForbidden, "rejected")
}
