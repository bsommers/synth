<?php

function renderSearchQuery(string $query): void {
    $output = "<p>Results for: " . $query . "</p>";
    // GOLD: CWE-079
    print($output);
}
