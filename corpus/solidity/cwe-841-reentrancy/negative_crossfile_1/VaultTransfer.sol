// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeVaultTransfer {
    function disburse(address recipient, uint256 amount) external {
        (bool success, ) = recipient.call{value: amount}("");
        require(success, "Failed");
    }
}
