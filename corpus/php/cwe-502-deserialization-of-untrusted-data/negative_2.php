<?php

function restoreSessionSafe(string $jsonPayload): mixed {
    return json_decode($jsonPayload, true);
}
