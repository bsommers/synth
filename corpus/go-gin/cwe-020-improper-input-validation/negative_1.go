package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
)

var allowed = map[string]bool{"status": true, "metrics": true, "health": true}

func SafeCheckHandler(c *gin.Context) {
	target := c.Query("target")
	if allowed[target] {
		c.String(http.StatusOK, "safe: "+target)
	} else {
		c.String(http.StatusBadRequest, "rejected")
	}
}
