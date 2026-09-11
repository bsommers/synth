<?php

function getSystemUptime(): string|false {
    return shell_exec("uptime");
}
