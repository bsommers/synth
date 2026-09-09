package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
)

func TransferHandler(c *gin.Context) {
	amount := c.PostForm("amount")
	recipient := c.PostForm("to")
	// GOLD: CWE-352
	c.String(http.StatusOK, "transferred "+amount+" to "+recipient)
}
