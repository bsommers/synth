<?php

function restoreSession(string $serializedData): mixed {
    // GOLD: CWE-502
    return unserialize($serializedData);
}
