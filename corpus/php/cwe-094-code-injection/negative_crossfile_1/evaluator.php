<?php

class CodeEvaluatorSafe {
    public static function evaluateAction(string $action): string {
        return match ($action) {
            'info' => 'v1.0.0',
            default => 'none',
        };
    }
}
