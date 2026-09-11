<?php

function verifyPasswordSafe(string $password, string $storedHash): bool {
    return password_verify($password, $storedHash);
}
