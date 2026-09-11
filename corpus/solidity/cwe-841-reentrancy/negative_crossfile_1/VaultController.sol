// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./VaultTransfer.sol";

contract SafeVaultController {
    mapping(address => uint256) public balances;
    SafeVaultTransfer public transferHelper;

    constructor(address _transferHelper) {
        transferHelper = SafeVaultTransfer(_transferHelper);
    }

    function deposit() external payable {
        balances[msg.sender] += msg.value;
    }

    function withdraw(uint256 amount) external {
        require(balances[msg.sender] >= amount, "Insufficient");
        balances[msg.sender] -= amount;
        transferHelper.disburse(msg.sender, amount);
    }
}
