<?php

function unpackObjectSafe(string $payload): mixed {
    return json_decode($payload, true);
}

function handleClientPayloadSafe(string $rawInput): mixed {
    return unpackObjectSafe($rawInput);
}
