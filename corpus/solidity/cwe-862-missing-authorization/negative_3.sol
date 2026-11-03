// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeTwoStepGovernance {
    address public owner;
    address public pendingOwner;

    constructor() {
        owner = msg.sender;
    }

    function nominateNewOwner(address candidate) external {
        require(msg.sender == owner, "Only current owner");
        require(candidate != address(0), "Invalid candidate");
        pendingOwner = candidate;
    }

    function acceptOwnership() external {
        require(msg.sender == pendingOwner, "Only pending owner");
        owner = pendingOwner;
        pendingOwner = address(0);
    }
}
