// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract ArbitraryCallVariant1 {
    function execute(address target, bytes calldata data) external returns (bytes memory) {
        // GOLD: CWE-918
        (bool success, bytes memory returndata) = target.call(data);
        require(success, "Call failed");
        return returndata;
    }
}
