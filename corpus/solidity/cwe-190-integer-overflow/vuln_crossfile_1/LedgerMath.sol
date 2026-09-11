// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract LedgerMath {
    function addUnchecked(uint256 a, uint256 b) external pure returns (uint256) {
        unchecked {
            // GOLD: CWE-190
            return a + b;
        }
    }
}
