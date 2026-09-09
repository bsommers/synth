package main

import (
	"net/http"
	"plugin"
	"github.com/gin-gonic/gin"
)

func runLookup(p *plugin.Plugin, symName string) (plugin.Symbol, error) {
	// GOLD: CWE-094
	return p.Lookup(symName)
}

func HandleEval(c *gin.Context) {
	// SOURCE: CWE-094
	symbol := c.Query("symbol")
	p, _ := plugin.Open("app.so")
	if p != nil {
		runLookup(p, symbol)
	}
	c.String(http.StatusOK, "ok")
}
