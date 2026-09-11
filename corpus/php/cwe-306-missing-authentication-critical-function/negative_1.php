<?php

function processRefundSafe(PDO $pdo, ?int $authenticatedUserId, int $orderId, float $amount): bool {
    if ($authenticatedUserId === null) {
        return false;
    }
    $stmt = $pdo->prepare("UPDATE orders SET refund_amount = :amt, status = 'refunded' WHERE id = :id");
    return $stmt->execute(['amt' => $amount, 'id' => $orderId]);
}
