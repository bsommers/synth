<?php

function processRefund(PDO $pdo, int $orderId, float $amount): void {
    // Financial transaction performed without authentication verification
    // GOLD: CWE-306
    $stmt = $pdo->prepare("UPDATE orders SET refund_amount = :amt, status = 'refunded' WHERE id = :id");
    $stmt->execute(['amt' => $amount, 'id' => $orderId]);
}
