package main

import (
	"io"
	"net/http"
	"os"
	"github.com/gin-gonic/gin"
)

func StoreHandler(c *gin.Context) {
	name := c.DefaultQuery("name", "avatar")
	// GOLD: CWE-434
	out, _ := os.Create("/var/www/uploads/" + name)
	if out != nil {
		io.Copy(out, c.Request.Body)
		out.Close()
	}
	c.String(http.StatusOK, "saved")
}
