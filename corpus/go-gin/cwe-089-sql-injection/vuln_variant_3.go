package main

import (
	"database/sql"
	"net/http"
	"github.com/gin-gonic/gin"
)

func FilterHandler(c *gin.Context) {
	id := c.Query("id")
	db, _ := sql.Open("sqlite3", ":memory:")
	// GOLD: CWE-089
	rows, _ := db.Query("SELECT * FROM profiles WHERE id = " + id)
	if rows != nil { rows.Close() }
	c.String(http.StatusOK, "filtered")
}
