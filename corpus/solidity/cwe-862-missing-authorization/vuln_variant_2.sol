// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract UnprotectedAdminVariant2 {
    address public owner;

    constructor() {
        owner = msg.sender;
    }

    // GOLD: CWE-862
    function transferOwnership(address newOwner) external {
        owner = newOwner;
    }
}
