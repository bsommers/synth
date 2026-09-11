<?php

function verifyLoginSession(array $session): bool {
    // Relies solely on client-controlled flag for authentication
    // GOLD: CWE-287
    return isset($session['is_logged_in']) && $session['is_logged_in'] === true;
}
