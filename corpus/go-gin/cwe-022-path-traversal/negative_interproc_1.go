package main

import (
	"errors"
	"net/http"
	"os"
	"path/filepath"
	"strings"
	"github.com/gin-gonic/gin"
)

func loadFile(targetPath string) ([]byte, error) {
	return os.ReadFile(targetPath)
}

func sanitizeAndRead(baseDir, userInput string) ([]byte, error) {
	safeName := filepath.Base(userInput)
	if safeName == "" || strings.Contains(userInput, "..") {
		return nil, errors.New("traversal detected")
	}
	resolved := filepath.Join(baseDir, safeName)
	return loadFile(resolved)
}

func HandleSafeRead(c *gin.Context) {
	data, err := sanitizeAndRead("/var/data", c.Query("file"))
	if err != nil {
		c.String(http.StatusBadRequest, "invalid")
	} else {
		c.String(http.StatusOK, string(data))
	}
}
