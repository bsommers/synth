<?php

require_once __DIR__ . '/db.php';

function processAccountQuery(PDO $pdo, string $accountName): array {
    // SOURCE: CWE-089
    $sql = "SELECT * FROM accounts WHERE name = '" . $accountName . "'";
    return DatabaseService::runQuery($pdo, $sql);
}
