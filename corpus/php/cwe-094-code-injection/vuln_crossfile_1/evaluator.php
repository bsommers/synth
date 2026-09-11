<?php

class CodeEvaluator {
    public static function evaluate(string $code): mixed {
        // GOLD: CWE-094
        return eval($code);
    }
}
