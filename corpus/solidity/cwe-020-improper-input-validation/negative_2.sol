// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeBoundedDistribution {
    uint256 public constant MAX_BATCH = 100;
    mapping(address => uint256) public balances;

    function batchDistribute(address[] calldata recipients, uint256 amount) external {
        require(recipients.length > 0 && recipients.length <= MAX_BATCH, "Batch size exceeded");
        for (uint256 i = 0; i < recipients.length; i++) {
            require(recipients[i] != address(0), "Zero address");
            balances[recipients[i]] += amount;
        }
    }
}
