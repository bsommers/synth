<?php
declare(strict_types=1);

const MAX_BATCH_ALLOCATION = 250;

function allocateBoundedBatch(string $rawCount): array {
    $options = ["options" => ["min_range" => 1, "max_range" => MAX_BATCH_ALLOCATION]];
    $validatedCount = filter_var($rawCount, FILTER_VALIDATE_INT, $options);
    if ($validatedCount === false) {
        throw new InvalidArgumentException("Batch count out of bounds");
    }
    return array_fill(0, $validatedCount, 0);
}
