<?php

class StorageService {
    public static function readFile(string $path): string|false {
        // GOLD: CWE-022
        return file_get_contents($path);
    }
}
