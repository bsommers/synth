<?php

class CommandRunner {
    public static function run(string $cmd): string|false {
        // GOLD: CWE-078
        return shell_exec($cmd);
    }
}
