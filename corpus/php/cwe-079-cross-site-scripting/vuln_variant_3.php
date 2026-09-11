<?php

function renderUserProfile(string $bio): void {
    // GOLD: CWE-079
    echo "<div class='bio'>" . $bio . "</div>";
}
