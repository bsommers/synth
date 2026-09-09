package main

import (
	"database/sql"
	"net/http"
	"github.com/gin-gonic/gin"
)

func queryDatabase(db *sql.DB, sqlStr string, param string) (*sql.Rows, error) {
	return db.Query(sqlStr, param)
}

func fetchRecord(db *sql.DB, rawInput string) (*sql.Rows, error) {
	return queryDatabase(db, "SELECT * FROM records WHERE username = ?", rawInput)
}

func HandleSafeSql(c *gin.Context) {
	db, _ := sql.Open("sqlite3", ":memory:")
	rows, _ := fetchRecord(db, c.Query("u"))
	if rows != nil { rows.Close() }
	c.String(http.StatusOK, "ok")
}
