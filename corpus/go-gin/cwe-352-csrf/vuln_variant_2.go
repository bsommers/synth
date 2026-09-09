package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
)

func UpdateEmailHandler(c *gin.Context) {
	email := c.PostForm("email")
	// GOLD: CWE-352
	c.String(http.StatusOK, "email updated to "+email)
}
