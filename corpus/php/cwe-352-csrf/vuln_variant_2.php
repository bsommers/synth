<?php

function updateUserPassword(PDO $pdo, int $userId, string $passwordHash): void {
    // Password change without CSRF token check
    // GOLD: CWE-352
    $stmt = $pdo->prepare("UPDATE users SET password_hash = :hash WHERE id = :id");
    $stmt->execute(['hash' => $passwordHash, 'id' => $userId]);
}
