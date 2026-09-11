// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract TimelockVariant2 {
    uint256 public unlockTime;
    address public beneficiary;

    constructor(uint256 _unlockTime, address _beneficiary) {
        unlockTime = _unlockTime;
        beneficiary = _beneficiary;
    }

    function release() external {
        // GOLD: CWE-362
        require(block.timestamp == unlockTime, "Invalid release time");
        payable(beneficiary).transfer(address(this).balance);
    }

    receive() external payable {}
}
