// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract ProtectedMintCustom {
    mapping(address => uint256) public balances;
    address public owner;

    constructor() {
        owner = msg.sender;
    }

    function mint(address to, uint256 amount) external {
        require(msg.sender == owner, "Unauthorized");
        balances[to] += amount;
    }
}
