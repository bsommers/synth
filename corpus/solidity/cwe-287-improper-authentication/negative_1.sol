// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract MsgSenderAuthSafe {
    address public owner;

    constructor() {
        owner = msg.sender;
    }

    function withdraw(address payable recipient) external {
        require(msg.sender == owner, "Not owner");
        recipient.transfer(address(this).balance);
    }

    receive() external payable {}
}
