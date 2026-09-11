<?php

function runEvaluatorSafe(string $action): string {
    return match ($action) {
        'status' => 'operational',
        'ping' => 'pong',
        default => 'unknown',
    };
}

function handleUserCodeSafe(string $action): string {
    return runEvaluatorSafe($action);
}
