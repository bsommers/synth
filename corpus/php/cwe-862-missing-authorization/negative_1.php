<?php

function deleteUserAccountSafe(PDO $pdo, array $currentUser, int $userId): bool {
    if (!isset($currentUser['role']) || $currentUser['role'] !== 'admin') {
        return false;
    }
    $stmt = $pdo->prepare("DELETE FROM users WHERE id = :id");
    return $stmt->execute(['id' => $userId]);
}
