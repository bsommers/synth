<?php

function changeUserEmailSafe(PDO $pdo, int $userId, string $newEmail, string $token, string $sessionToken): bool {
    if (!hash_equals($sessionToken, $token)) {
        return false;
    }
    $stmt = $pdo->prepare("UPDATE users SET email = :email WHERE id = :id");
    return $stmt->execute(['email' => $newEmail, 'id' => $userId]);
}
