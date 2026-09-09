package main

import (
	"database/sql"
	"net/http"
	"github.com/gin-gonic/gin"
)

func UserHandler(c *gin.Context) {
	user := c.Query("user")
	db, _ := sql.Open("sqlite3", ":memory:")
	// GOLD: CWE-089
	rows, _ := db.Query("SELECT * FROM accounts WHERE name = '" + user + "'")
	if rows != nil { rows.Close() }
	c.String(http.StatusOK, "queried")
}
