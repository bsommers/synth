package main

import (
	"net/http"
	"os"
	"path/filepath"
	"github.com/gin-gonic/gin"
)

var allowedFiles = map[string]bool{"doc.pdf": true, "report.csv": true}

func SafeReadHandler(c *gin.Context) {
	base := filepath.Base(c.Query("file"))
	if allowedFiles[base] {
		data, _ := os.ReadFile(filepath.Join("/var/data", base))
		c.String(http.StatusOK, string(data))
	} else {
		c.String(http.StatusForbidden, "forbidden")
	}
}
