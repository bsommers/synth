<?php

function deleteUserAccount(PDO $pdo, int $userId): void {
    // Deletes user account with no authorization check
    // GOLD: CWE-862
    $stmt = $pdo->prepare("DELETE FROM users WHERE id = :id");
    $stmt->execute(['id' => $userId]);
}
