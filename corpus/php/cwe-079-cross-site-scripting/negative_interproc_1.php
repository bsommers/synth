<?php

function renderHtmlOutputSafe(string $content): void {
    echo $content;
}

function handleProfileViewSafe(string $rawBio): void {
    $safeBio = htmlspecialchars($rawBio, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
    $html = "<div class='profile'>" . $safeBio . "</div>";
    renderHtmlOutputSafe($html);
}
