// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract InternalVaultVariant2 {
    mapping(address => uint256) public balances;

    // GOLD: CWE-276
    function _updateInternalBalance(address user, uint256 amount) public {
        balances[user] += amount;
    }
}
