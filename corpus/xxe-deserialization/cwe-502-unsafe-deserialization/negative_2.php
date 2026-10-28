<?php
// CWE-502 Negative: Safe structured deserialization using JSON decode

function restore_session_state_safe(string $untrusted_cookie): array {
    return json_decode($untrusted_cookie, true, 16, JSON_THROW_ON_ERROR);
}
