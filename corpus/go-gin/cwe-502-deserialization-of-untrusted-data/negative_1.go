package main

import (
	"encoding/json"
	"net/http"
	"github.com/gin-gonic/gin"
)

func SafeJsonHandler(c *gin.Context) {
	var data map[string]any
	json.NewDecoder(c.Request.Body).Decode(&data)
	c.JSON(http.StatusOK, data)
}
