<?php
// CWE-502: Deserialization of Untrusted Data via PHP unserialize

function restore_session_state(string $untrusted_cookie) {
    // GOLD: CWE-502
    return unserialize($untrusted_cookie);
}
