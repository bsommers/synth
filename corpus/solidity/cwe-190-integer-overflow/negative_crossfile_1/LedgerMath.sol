// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeLedgerMath {
    function addChecked(uint256 a, uint256 b) external pure returns (uint256) {
        return a + b;
    }
}
