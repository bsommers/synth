<?php

function unpackObject(string $payload): mixed {
    // GOLD: CWE-502
    return unserialize($payload);
}

function ingestClientPayload(string $rawInput): mixed {
    // SOURCE: CWE-502
    return unpackObject($rawInput);
}
