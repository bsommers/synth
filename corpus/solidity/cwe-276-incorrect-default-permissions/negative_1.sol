// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract InternalVaultSafe {
    mapping(address => uint256) public balances;

    function _updateInternalBalance(address user, uint256 amount) internal {
        balances[user] += amount;
    }
}
