// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract UnboundedLoopVariant2 {
    mapping(address => uint256) public balances;

    function batchDistribute(address[] calldata recipients, uint256 amount) external {
        // GOLD: CWE-020
        for (uint256 i = 0; i < recipients.length; i++) {
            balances[recipients[i]] += amount;
        }
    }
}
