// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./VaultTransfer.sol";

contract VaultController {
    mapping(address => uint256) public balances;
    VaultTransfer public transferHelper;

    constructor(address _transferHelper) {
        transferHelper = VaultTransfer(_transferHelper);
    }

    function deposit() external payable {
        balances[msg.sender] += msg.value;
    }

    // SOURCE: CWE-841
    function withdraw(uint256 amount) external {
        require(balances[msg.sender] >= amount, "Insufficient");
        transferHelper.disburse(msg.sender, amount);
        balances[msg.sender] -= amount;
    }
}
