<?php
declare(strict_types=1);

function computeMetricSafely(string $op, string $rawLeft, string $rawRight): int {
    $left = filter_var($rawLeft, FILTER_VALIDATE_INT);
    $right = filter_var($rawRight, FILTER_VALIDATE_INT);
    if ($left === false || $right === false) {
        throw new InvalidArgumentException("Operands must be integers");
    }
    return match ($op) {
        "add" => $left + $right,
        "sub" => $left - $right,
        "mul" => $left * $right,
        default => throw new DomainException("Unsupported metric operation"),
    };
}
