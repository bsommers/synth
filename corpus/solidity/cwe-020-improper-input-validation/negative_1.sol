// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeTreasuryAddress {
    address public treasury;

    function setTreasury(address newTreasury) external {
        require(newTreasury != address(0), "Invalid zero address");
        treasury = newTreasury;
    }
}
