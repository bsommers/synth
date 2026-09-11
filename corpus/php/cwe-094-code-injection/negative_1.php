<?php

function executeAllowedOperation(string $op, int $a, int $b): int {
    return match ($op) {
        'add' => $a + $b,
        'sub' => $a - $b,
        default => 0,
    };
}
