<?php

function displayFile(string $filename): void {
    $cmd = "cat " . $filename;
    // GOLD: CWE-078
    system($cmd);
}
