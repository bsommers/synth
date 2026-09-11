<?php

function getUserById(PDO $pdo, string $id): array {
    $sql = "SELECT * FROM users WHERE id = '" . $id . "'";
    // GOLD: CWE-089
    $stmt = $pdo->query($sql);
    return $stmt->fetchAll(PDO::FETCH_ASSOC);
}
