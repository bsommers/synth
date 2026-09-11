// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeDisburser {
    function disburse(address payable target, uint256 amount) external {
        (bool success, ) = target.call{value: amount}("");
        require(success, "Disbursement failed");
    }
}
