package main

import (
	"net/http"
	"strconv"
	"github.com/gin-gonic/gin"
)

func SafeCalcHandler(c *gin.Context) {
	a, _ := strconv.Atoi(c.Query("a"))
	b, _ := strconv.Atoi(c.Query("b"))
	c.String(http.StatusOK, strconv.Itoa(a+b))
}
