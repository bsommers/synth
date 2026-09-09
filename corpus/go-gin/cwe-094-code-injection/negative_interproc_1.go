package main

import (
	"net/http"
	"strconv"
	"github.com/gin-gonic/gin"
)

func runEval(n int) int {
	return n * 2
}

func parseAndEval(raw string) int {
	n, _ := strconv.Atoi(raw)
	return runEval(n)
}

func HandleSafeEval(c *gin.Context) {
	res := parseAndEval(c.Query("expression"))
	c.String(http.StatusOK, strconv.Itoa(res))
}
