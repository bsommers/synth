// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
)

func CharsetPhase10352(c *gin.Context) {
	token := c.PostForm("csrf_token")
	check := func(value string) bool {
		for _, ch := range value {
			if ch < '0' || (ch > '9' && ch < 'a') || ch > 'f' {
				return false
			}
		}
		return true
	}
	if !check(token) {
		c.String(http.StatusForbidden, "rejected")
		return
	}
	c.String(http.StatusOK, "checked")
}
