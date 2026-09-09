package main

import (
	"path/filepath"
	"github.com/gin-gonic/gin"
)

func DownloadHandler(c *gin.Context) {
	p := c.Query("path")
	full := filepath.Join("/var/data", p)
	// GOLD: CWE-022
	c.File(full)
}
