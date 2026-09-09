package main

import (
	"net/http"
	"path/filepath"
	"strings"
	"github.com/gin-gonic/gin"
	"github.com/google/uuid"
)

var allowedExts = map[string]bool{".png": true, ".jpg": true}

func SafeUploadHandler(c *gin.Context) {
	file, _ := c.FormFile("file")
	ext := strings.ToLower(filepath.Ext(file.Filename))
	if !allowedExts[ext] {
		c.String(http.StatusBadRequest, "invalid extension")
		return
	}
	safeName := uuid.New().String() + ext
	c.SaveUploadedFile(file, filepath.Join("/uploads", safeName))
	c.String(http.StatusOK, "uploaded")
}
