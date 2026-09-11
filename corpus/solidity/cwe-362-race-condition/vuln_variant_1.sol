// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract TimestampLotteryVariant1 {
    function play() external payable {
        require(msg.value == 0.1 ether, "Requires 0.1 ETH");
        // GOLD: CWE-362
        if (block.timestamp % 2 == 0) {
            payable(msg.sender).transfer(address(this).balance);
        }
    }

    receive() external payable {}
}
