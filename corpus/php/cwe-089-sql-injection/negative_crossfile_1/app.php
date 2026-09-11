<?php

require_once __DIR__ . '/db.php';

function processAccountQuerySafe(PDO $pdo, string $accountName): array {
    $sql = "SELECT * FROM accounts WHERE name = :name";
    return DatabaseServiceSafe::runParamQuery($pdo, $sql, ['name' => $accountName]);
}
