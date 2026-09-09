package main

import (
	"database/sql"
	"net/http"
	"github.com/gin-gonic/gin"
)

func SearchHandler(c *gin.Context) {
	q := c.Query("q")
	db, _ := sql.Open("sqlite3", ":memory:")
	// GOLD: CWE-089
	rows, _ := db.Query("SELECT * FROM items WHERE desc LIKE '%" + q + "%'")
	if rows != nil { rows.Close() }
	c.String(http.StatusOK, "searched")
}
