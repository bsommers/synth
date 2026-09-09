package main

import (
	"mime/multipart"
	"net/http"
	"path/filepath"
	"strings"
	"github.com/gin-gonic/gin"
	"github.com/google/uuid"
)

func savePayload(c *gin.Context, dest string, f *multipart.FileHeader) {
	c.SaveUploadedFile(f, dest)
}

func validateAndSave(c *gin.Context, f *multipart.FileHeader) {
	ext := strings.ToLower(filepath.Ext(f.Filename))
	if ext != ".png" && ext != ".jpg" {
		c.String(http.StatusBadRequest, "invalid format")
		return
	}
	safeName := uuid.New().String() + ext
	savePayload(c, filepath.Join("/uploads", safeName), f)
	c.String(http.StatusOK, "ok")
}

func HandleSafeUpload(c *gin.Context) {
	file, _ := c.FormFile("file")
	validateAndSave(c, file)
}
