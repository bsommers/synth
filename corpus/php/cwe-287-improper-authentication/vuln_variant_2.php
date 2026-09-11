<?php

function checkPasswordHash(string $computedHash, string $storedHash): bool {
    // Insecure loose comparison vulnerable to type juggling
    // GOLD: CWE-287
    return $computedHash == $storedHash;
}
