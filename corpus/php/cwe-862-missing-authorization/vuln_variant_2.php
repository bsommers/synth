<?php

function updateSystemSetting(PDO $pdo, string $key, string $value): void {
    // Updates system settings without role verification
    // GOLD: CWE-862
    $stmt = $pdo->prepare("UPDATE settings SET setting_value = :val WHERE setting_key = :k");
    $stmt->execute(['val' => $value, 'k' => $key]);
}
