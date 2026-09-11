// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SendPayoutVariant2 {
    mapping(address => uint256) public credits;

    function disburse(address payable recipient) external {
        uint256 amount = credits[recipient];
        credits[recipient] = 0;

        // GOLD: CWE-252
        recipient.send(amount);
    }
}
