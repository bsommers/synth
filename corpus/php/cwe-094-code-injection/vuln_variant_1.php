<?php

function executeCustomCode(string $code): mixed {
    // GOLD: CWE-094
    return eval($code);
}
