package main

import (
	"errors"
	"io"
	"net/http"
	"net/url"
	"github.com/gin-gonic/gin"
)

func requestRemote(uriTarget string) ([]byte, error) {
	resp, err := http.Get(uriTarget)
	if err != nil { return nil, err }
	defer resp.Body.Close()
	return io.ReadAll(resp.Body)
}

func validateAndFetch(userUrl string) ([]byte, error) {
	u, err := url.Parse(userUrl)
	if err != nil || u.Scheme != "https" || u.Hostname() != "trusted.example.com" {
		return nil, errors.New("untrusted host")
	}
	return requestRemote(u.String())
}

func HandleSafeSsrf(c *gin.Context) {
	data, err := validateAndFetch(c.Query("target"))
	if err != nil {
		c.String(http.StatusForbidden, "forbidden")
	} else {
		c.String(http.StatusOK, string(data))
	}
}
