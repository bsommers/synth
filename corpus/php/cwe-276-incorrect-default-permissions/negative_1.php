<?php

function createSecureDirectorySafe(string $dirPath): bool {
    return mkdir($dirPath, 0750, true);
}
