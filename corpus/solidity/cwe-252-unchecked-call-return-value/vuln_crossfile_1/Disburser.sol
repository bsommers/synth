// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Disburser {
    function disburse(address payable target, uint256 amount) external {
        // GOLD: CWE-252
        target.call{value: amount}("");
    }
}
