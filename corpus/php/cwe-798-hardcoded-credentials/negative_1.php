<?php

function getDatabaseConnectionSafe(): PDO {
    $password = getenv("DB_PASSWORD") ?: "";
    return new PDO("mysql:host=localhost;dbname=app", "root", $password);
}
