<?php

function executePrepared(PDO $pdo, string $sql, array $params): array {
    $stmt = $pdo->prepare($sql);
    $stmt->execute($params);
    return $stmt->fetchAll(PDO::FETCH_ASSOC);
}

function handleUserLookupSafe(PDO $pdo, string $userId): array {
    $query = "SELECT * FROM users WHERE id = :id";
    return executePrepared($pdo, $query, ['id' => $userId]);
}
