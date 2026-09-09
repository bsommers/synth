package main

import (
	"encoding/gob"
	"net/http"
	"github.com/gin-gonic/gin"
)

func StreamHandler(c *gin.Context) {
	var obj any
	// GOLD: CWE-502
	gob.NewDecoder(c.Request.Body).Decode(&obj)
	c.JSON(http.StatusOK, obj)
}
