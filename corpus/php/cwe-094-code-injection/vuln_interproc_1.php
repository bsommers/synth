<?php

function runEvaluator(string $code): mixed {
    // GOLD: CWE-094
    return eval($code);
}

function handleUserCode(string $expression): mixed {
    // SOURCE: CWE-094
    $code = "return (" . $expression . ");";
    return runEvaluator($code);
}
