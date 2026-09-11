<?php

require_once __DIR__ . '/evaluator.php';

function dispatchDynamicActionSafe(string $action): string {
    return CodeEvaluatorSafe::evaluateAction($action);
}
