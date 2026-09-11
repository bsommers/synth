<?php

class DatabaseService {
    public static function runQuery(PDO $pdo, string $sql): array {
        // GOLD: CWE-089
        $stmt = $pdo->query($sql);
        return $stmt->fetchAll(PDO::FETCH_ASSOC);
    }
}
