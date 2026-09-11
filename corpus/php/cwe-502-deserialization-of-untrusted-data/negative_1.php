<?php

function getStaticDefaults(): mixed {
    $data = 'a:2:{s:5:"theme";s:4:"dark";s:8:"fontsize";i:14;}';
    return unserialize($data, ['allowed_classes' => false]);
}
