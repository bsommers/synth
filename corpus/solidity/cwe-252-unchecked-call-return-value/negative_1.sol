// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafePayoutChecked {
    function payout(address payable recipient, uint256 amount) external {
        (bool success, ) = recipient.call{value: amount}("");
        require(success, "Payout failed");
    }
}
