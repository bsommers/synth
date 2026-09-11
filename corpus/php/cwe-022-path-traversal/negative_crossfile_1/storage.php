<?php

class StorageServiceSafe {
    public static function readFile(string $path): string|false {
        return file_get_contents($path);
    }
}
