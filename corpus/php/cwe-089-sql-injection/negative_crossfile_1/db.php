<?php

class DatabaseServiceSafe {
    public static function runParamQuery(PDO $pdo, string $sql, array $params): array {
        $stmt = $pdo->prepare($sql);
        $stmt->execute($params);
        return $stmt->fetchAll(PDO::FETCH_ASSOC);
    }
}
