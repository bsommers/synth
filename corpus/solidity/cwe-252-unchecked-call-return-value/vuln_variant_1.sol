// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract PayoutVariant1 {
    function payout(address payable recipient, uint256 amount) external {
        // GOLD: CWE-252
        recipient.call{value: amount}("");
    }
}
