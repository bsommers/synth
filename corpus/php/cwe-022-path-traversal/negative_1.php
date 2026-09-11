<?php

function getStaticConfig(): string|false {
    return file_get_contents("/etc/myapp/config.json");
}
