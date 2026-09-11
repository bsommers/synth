// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeTokenLedgerInterproc1 {
    mapping(address => uint256) public balances;

    function _addBalance(address user, uint256 amount) internal {
        balances[user] += amount;
    }

    function credit(address account, uint256 amount) external {
        _addBalance(account, amount);
    }
}
