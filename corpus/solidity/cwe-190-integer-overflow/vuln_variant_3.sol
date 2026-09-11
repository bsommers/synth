// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract DowncastOverflowVariant3 {
    mapping(address => uint8) public smallBalances;

    function setSmallBalance(uint256 largeValue) external {
        // GOLD: CWE-190
        smallBalances[msg.sender] = uint8(largeValue);
    }
}
