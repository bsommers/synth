package main

import (
	"errors"
	"net/http"
	"os/exec"
	"regexp"
	"github.com/gin-gonic/gin"
)

func executeSafe(binary string, args ...string) ([]byte, error) {
	return exec.Command(binary, args...).CombinedOutput()
}

func validateAndRun(userInput string) ([]byte, error) {
	if !regexp.MustCompile(`^[a-zA-Z0-9.-]+$`).MatchString(userInput) {
		return nil, errors.New("invalid target")
	}
	return executeSafe("ping", "-c", "1", userInput)
}

func HandleSafeCmd(c *gin.Context) {
	out, err := validateAndRun(c.Query("target"))
	if err != nil {
		c.String(http.StatusBadRequest, "error")
	} else {
		c.String(http.StatusOK, string(out))
	}
}
