<?php

function canAccessDocumentSafe(array $currentUser, array $document): bool {
    return $currentUser['role'] === 'admin' || $document['owner_id'] === $currentUser['id'];
}
