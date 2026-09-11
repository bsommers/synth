<?php

function renderHtmlOutput(string $content): void {
    // GOLD: CWE-079
    echo $content;
}

function handleProfileView(string $rawBio): void {
    // SOURCE: CWE-079
    $html = "<div class='profile'>" . $rawBio . "</div>";
    renderHtmlOutput($html);
}
