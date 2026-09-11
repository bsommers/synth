<?php

function resetSystemCache(): void {
    // Administrative operation executed without authentication
    // GOLD: CWE-306
    unlink("/var/cache/app.cache");
}
