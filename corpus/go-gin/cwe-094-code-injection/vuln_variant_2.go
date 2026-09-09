package main

import (
	"net/http"
	"plugin"
	"github.com/gin-gonic/gin"
)

func ExecHandler(c *gin.Context) {
	sym := c.Query("sym")
	p, _ := plugin.Open("module.so")
	if p != nil {
		// GOLD: CWE-094
		f, _ := p.Lookup(sym)
		if f != nil { c.String(http.StatusOK, "found") }
	}
}
