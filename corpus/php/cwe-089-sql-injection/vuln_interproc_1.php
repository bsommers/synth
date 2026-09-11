<?php

function executeQuery(PDO $pdo, string $sql): array {
    // GOLD: CWE-089
    $stmt = $pdo->query($sql);
    return $stmt->fetchAll(PDO::FETCH_ASSOC);
}

function handleUserLookup(PDO $pdo, string $userId): array {
    // SOURCE: CWE-089
    $query = "SELECT * FROM users WHERE id = '" . $userId . "'";
    return executeQuery($pdo, $query);
}
