// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract TokenLedgerInterproc1 {
    mapping(address => uint256) public balances;

    function _addBalance(address user, uint256 amount) internal {
        unchecked {
            // GOLD: CWE-190
            balances[user] += amount;
        }
    }

    // SOURCE: CWE-190
    function credit(address account, uint256 amount) external {
        _addBalance(account, amount);
    }
}
