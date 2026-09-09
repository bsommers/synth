package main

import (
	"net/http"
	"path/filepath"
	"github.com/gin-gonic/gin"
)

func UploadHandler(c *gin.Context) {
	file, _ := c.FormFile("file")
	// GOLD: CWE-434
	c.SaveUploadedFile(file, filepath.Join("/uploads", file.Filename))
	c.String(http.StatusOK, "uploaded")
}
