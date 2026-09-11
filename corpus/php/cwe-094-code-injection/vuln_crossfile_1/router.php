<?php

require_once __DIR__ . '/evaluator.php';

function dispatchDynamicAction(string $userInput): mixed {
    // SOURCE: CWE-094
    $payload = "return (" . $userInput . ");";
    return CodeEvaluator::evaluate($payload);
}
