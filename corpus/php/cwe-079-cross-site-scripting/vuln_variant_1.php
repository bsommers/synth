<?php

function renderGreeting(string $username): void {
    $html = "<div>Welcome, " . $username . "</div>";
    // GOLD: CWE-079
    echo $html;
}
