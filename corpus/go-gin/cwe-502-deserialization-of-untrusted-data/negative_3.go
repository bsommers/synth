// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"encoding/json"
)

func CharsetPhase10502(c *gin.Context) {
	raw := c.Query("q")
	check := func(value string) bool {
		for _, ch := range value {
			if ch < '0' || (ch > '9' && ch != '.') {
				return false
			}
		}
		return true
	}
	if !check(raw) {
		c.String(http.StatusBadRequest, "rejected")
		return
	}
	c.String(http.StatusOK, "checked")
}
