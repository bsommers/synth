// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeVaultInterproc1 {
    mapping(address => uint256) public balances;

    function deposit() external payable {
        balances[msg.sender] += msg.value;
    }

    function _executeTransfer(address to, uint256 amount) internal {
        (bool success, ) = to.call{value: amount}("");
        require(success, "Transfer failed");
    }

    function requestWithdraw(uint256 amount) external {
        require(balances[msg.sender] >= amount, "Insufficient balance");
        balances[msg.sender] -= amount;
        _executeTransfer(msg.sender, amount);
    }
}
