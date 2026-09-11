<?php

function canAccessDocument(array $currentUser, array $document): bool {
    // Incomplete authorization check allows access if user is guest or document flag matches
    // GOLD: CWE-863
    return $currentUser['is_guest'] || $document['owner_id'] === $currentUser['id'];
}
