package main

import (
	"net/http"
	"plugin"
	"github.com/gin-gonic/gin"
)

func CalcHandler(c *gin.Context) {
	mod := c.Query("mod")
	// GOLD: CWE-094
	p, _ := plugin.Open(mod)
	if p != nil { c.String(http.StatusOK, "opened") }
}
