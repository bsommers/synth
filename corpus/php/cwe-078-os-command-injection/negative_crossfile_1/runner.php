<?php

class CommandRunnerSafe {
    public static function run(string $cmd): string|false {
        return shell_exec($cmd);
    }
}
