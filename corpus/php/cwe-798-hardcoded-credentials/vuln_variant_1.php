<?php

function getDatabaseConnection(): PDO {
    // GOLD: CWE-798
    $password = "SuperSecretDbPassword123!";
    return new PDO("mysql:host=localhost;dbname=app", "root", $password);
}
