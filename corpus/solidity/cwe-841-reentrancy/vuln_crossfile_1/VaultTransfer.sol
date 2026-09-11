// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract VaultTransfer {
    function disburse(address recipient, uint256 amount) external {
        // GOLD: CWE-841
        (bool success, ) = recipient.call{value: amount}("");
        require(success, "Failed");
    }
}
