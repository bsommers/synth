// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract UnprotectedMintVariant1 {
    mapping(address => uint256) public balances;
    address public owner;

    constructor() {
        owner = msg.sender;
    }

    // GOLD: CWE-862
    function mint(address to, uint256 amount) external {
        balances[to] += amount;
    }
}
