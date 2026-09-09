package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
)

const validToken = "gin_secret_csrf_123"

func SafeTransferHandler(c *gin.Context) {
	token := c.PostForm("csrf_token")
	if token != validToken {
		c.String(http.StatusForbidden, "invalid csrf token")
		return
	}
	c.String(http.StatusOK, "safely transferred "+c.PostForm("amount"))
}
