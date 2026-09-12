// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract ArbitraryDelegateCallVariant2 {
    function forward(address target, bytes calldata data) external returns (bytes memory) {
        // GOLD: CWE-829
        (bool success, bytes memory returndata) = target.delegatecall(data);
        require(success, "Delegatecall failed");
        return returndata;
    }
}
