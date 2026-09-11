<?php

function deleteUserByEmail(PDO $pdo, string $email): int {
    $sql = "DELETE FROM users WHERE email = '" . $email . "'";
    // GOLD: CWE-089
    return $pdo->exec($sql);
}
