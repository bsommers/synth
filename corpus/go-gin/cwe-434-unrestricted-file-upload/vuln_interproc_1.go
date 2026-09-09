package main

import (
	"mime/multipart"
	"net/http"
	"path/filepath"
	"github.com/gin-gonic/gin"
)

func savePayload(c *gin.Context, dest string, f *multipart.FileHeader) {
	// GOLD: CWE-434
	c.SaveUploadedFile(f, dest)
}

func HandleUpload(c *gin.Context) {
	// SOURCE: CWE-434
	file, _ := c.FormFile("file")
	target := filepath.Join("/uploads", file.Filename)
	savePayload(c, target, file)
	c.String(http.StatusOK, "ok")
}
