// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract ZeroAddressVariant1 {
    address public treasury;

    function setTreasury(address newTreasury) external {
        // GOLD: CWE-020
        treasury = newTreasury;
    }
}
