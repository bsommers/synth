package main

import (
	"errors"
	"net"
	"net/http"
	"strconv"
	"github.com/gin-gonic/gin"
)

func performConnect(port string) error {
	conn, err := net.Dial("tcp", "127.0.0.1:"+port)
	if err == nil {
		conn.Close()
	}
	return err
}

func guardAndConnect(rawPort string) error {
	p, err := strconv.Atoi(rawPort)
	if err != nil || p < 1024 || p > 65535 {
		return errors.New("forbidden port")
	}
	return performConnect(strconv.Itoa(p))
}

func SafeInterprocHandler(c *gin.Context) {
	if err := guardAndConnect(c.Query("port")); err == nil {
		c.String(http.StatusOK, "ok")
	} else {
		c.String(http.StatusBadRequest, "error")
	}
}
