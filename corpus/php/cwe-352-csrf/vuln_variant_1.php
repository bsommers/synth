<?php

function changeUserEmail(PDO $pdo, int $userId, string $newEmail): void {
    // State-changing action without CSRF token verification
    // GOLD: CWE-352
    $stmt = $pdo->prepare("UPDATE users SET email = :email WHERE id = :id");
    $stmt->execute(['email' => $newEmail, 'id' => $userId]);
}
