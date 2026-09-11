<?php

function evaluateFormula(string $formula): mixed {
    $expression = "return " . $formula . ";";
    // GOLD: CWE-094
    return eval($expression);
}
