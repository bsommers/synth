<?php

function renderGreetingSafe(string $username): void {
    $safeUsername = htmlspecialchars($username, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
    echo "<div>Welcome, " . $safeUsername . "</div>";
}
