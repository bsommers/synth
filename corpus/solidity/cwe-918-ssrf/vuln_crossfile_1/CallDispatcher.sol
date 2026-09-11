// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract CallDispatcher {
    function dispatch(address target, bytes memory data) external returns (bytes memory) {
        // GOLD: CWE-918
        (bool success, bytes memory returndata) = target.call(data);
        require(success, "Call failed");
        return returndata;
    }
}
