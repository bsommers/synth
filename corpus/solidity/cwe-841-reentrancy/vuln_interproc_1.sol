// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract VaultInterproc1 {
    mapping(address => uint256) public balances;

    function deposit() external payable {
        balances[msg.sender] += msg.value;
    }

    function _executeTransfer(address to, uint256 amount) internal {
        // GOLD: CWE-841
        (bool success, ) = to.call{value: amount}("");
        require(success, "Transfer failed");
    }

    // SOURCE: CWE-841
    function requestWithdraw(uint256 amount) external {
        require(balances[msg.sender] >= amount, "Insufficient balance");
        _executeTransfer(msg.sender, amount);
        balances[msg.sender] -= amount;
    }
}
