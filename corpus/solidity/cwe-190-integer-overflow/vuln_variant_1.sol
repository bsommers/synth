// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract TokenVaultOverflowVariant1 {
    mapping(address => uint256) public balances;

    function deposit(uint256 amount) external {
        unchecked {
            // GOLD: CWE-190
            balances[msg.sender] += amount;
        }
    }
}
