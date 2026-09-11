<?php

function getActiveCategories(PDO $pdo): array {
    $sql = "SELECT id, name FROM categories WHERE is_active = 1";
    $stmt = $pdo->query($sql);
    return $stmt->fetchAll(PDO::FETCH_ASSOC);
}
