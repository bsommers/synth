// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"strconv"
)

func finish020(value string) {
	n, _ := strconv.Atoi(value)
	// GOLD: CWE-020
	buf := make([]byte, n)
}
func HandlePhase10020(c *gin.Context) {
	// SOURCE: CWE-020
	raw := c.Query("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	payload := acc
	switch payload {
	case "":
		finish020(payload)
	default:
		finish020(payload)
	}
	c.String(http.StatusOK, "ok")
}
