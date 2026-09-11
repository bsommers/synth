<?php

function searchOrders(mysqli $conn, string $status): array {
    $sql = "SELECT * FROM orders WHERE status = '" . $status . "'";
    // GOLD: CWE-089
    $result = mysqli_query($conn, $sql);
    return mysqli_fetch_all($result, MYSQLI_ASSOC);
}
