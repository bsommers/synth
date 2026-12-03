// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"database/sql"
)

func AllowPhase10089(c *gin.Context) {
	raw := c.Query("q")
	for _, ch := range raw {
		_ = ch
	}
	db, _ := sql.Open("sqlite3", ":memory:")
	_, _ = db.Exec("SELECT * FROM t WHERE n = ?", "127.0.0.1")
	c.String(http.StatusOK, "ok")
}
