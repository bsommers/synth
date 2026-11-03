// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafePullPaymentEscrow {
    mapping(address => uint256) publicpendingCredits;

    function recordCredit(address payee) external payable {
        require(payee != address(0), "Invalid payee");
        publicpendingCredits[payee] += msg.value;
    }

    function withdrawCredits() external {
        uint256 payment = publicpendingCredits[msg.sender];
        require(payment > 0, "No pending credits");
        publicpendingCredits[msg.sender] = 0;
        (bool success, ) = msg.sender.call{value: payment}("");
        require(success, "Credit withdrawal failed");
    }
}
