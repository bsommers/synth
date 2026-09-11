// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract TxOriginAuthVariant1 {
    address public owner;

    constructor() {
        owner = msg.sender;
    }

    function withdraw(address payable recipient) external {
        // GOLD: CWE-287
        require(tx.origin == owner, "Not owner");
        recipient.transfer(address(this).balance);
    }

    receive() external payable {}
}
