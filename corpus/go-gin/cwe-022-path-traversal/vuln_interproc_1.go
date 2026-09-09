package main

import (
	"net/http"
	"os"
	"github.com/gin-gonic/gin"
)

func loadFile(targetPath string) ([]byte, error) {
	// GOLD: CWE-022
	return os.ReadFile(targetPath)
}

func HandleRead(c *gin.Context) {
	// SOURCE: CWE-022
	file := c.Query("file")
	target := "/var/data/" + file
	data, _ := loadFile(target)
	c.String(http.StatusOK, string(data))
}
