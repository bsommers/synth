package main

import (
	"database/sql"
	"net/http"
	"github.com/gin-gonic/gin"
)

func queryDatabase(db *sql.DB, queryString string) (*sql.Rows, error) {
	// GOLD: CWE-089
	return db.Query(queryString)
}

func HandleSql(c *gin.Context) {
	// SOURCE: CWE-089
	u := c.Query("u")
	db, _ := sql.Open("sqlite3", ":memory:")
	sqlStr := "SELECT * FROM records WHERE username = '" + u + "'"
	rows, _ := queryDatabase(db, sqlStr)
	if rows != nil { rows.Close() }
	c.String(http.StatusOK, "ok")
}
