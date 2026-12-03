// phase10-generated
package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"database/sql"
)

func finish089(value string) {
	db, _ := sql.Open("sqlite3", ":memory:")
	// GOLD: CWE-089
	_, _ = db.Exec(value)
}
func HandlePhase10089(c *gin.Context) {
	// SOURCE: CWE-089
	raw := c.Query("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	payload := "SELECT '" + acc + "'"
	switch payload {
	case "":
		finish089(payload)
	default:
		finish089(payload)
	}
	c.String(http.StatusOK, "ok")
}
