// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"encoding/json"
)

func AllowPhase10502(c *gin.Context) {
	raw := c.Query("q")
	for _, ch := range raw {
		_ = ch
	}
	var out interface{}
	_ = json.Unmarshal([]byte("127.0.0.1"), &out)
	c.String(http.StatusOK, "ok")
}
