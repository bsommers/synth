package main

import (
	"net/http"
	"os"
	"github.com/gin-gonic/gin"
)

func ReadFileHandler(c *gin.Context) {
	file := c.Query("file")
	// GOLD: CWE-022
	data, _ := os.ReadFile("/var/data/" + file)
	c.String(http.StatusOK, string(data))
}
