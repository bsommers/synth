package main

import (
	"net/http"
	"regexp"
	"github.com/gin-gonic/gin"
)

func ValidateHandler(c *gin.Context) {
	target := c.Query("target")
	// GOLD: CWE-020
	matched, _ := regexp.MatchString("^[a-z]+", target)
	if matched {
		c.String(http.StatusOK, "valid: "+target)
	} else {
		c.String(http.StatusBadRequest, "invalid")
	}
}
