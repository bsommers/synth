// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeTokenVaultChecked {
    mapping(address => uint256) public balances;

    function deposit(uint256 amount) external {
        // Solidity 0.8+ reverts automatically on overflow
        balances[msg.sender] += amount;
    }
}
