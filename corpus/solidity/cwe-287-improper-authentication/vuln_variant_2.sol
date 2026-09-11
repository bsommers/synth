// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract TxOriginTransferVariant2 {
    address public owner;

    constructor() {
        owner = msg.sender;
    }

    function transferOwnership(address newOwner) external {
        // GOLD: CWE-287
        require(tx.origin == owner, "Not owner");
        owner = newOwner;
    }
}
