// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract BatchTransferVariant2 {
    mapping(address => uint256) public balances;

    function batchBuy(uint256 count, uint256 unitPrice) external {
        unchecked {
            // GOLD: CWE-190
            uint256 total = count * unitPrice;
            balances[msg.sender] += total;
        }
    }
}
