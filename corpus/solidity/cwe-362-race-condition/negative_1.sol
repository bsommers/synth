// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeTimelock {
    uint256 public immutable unlockTime;
    address public immutable beneficiary;

    constructor(uint256 _unlockTime, address _beneficiary) {
        unlockTime = _unlockTime;
        beneficiary = _beneficiary;
    }

    function release() external {
        require(block.timestamp >= unlockTime, "Tokens locked");
        payable(beneficiary).transfer(address(this).balance);
    }

    receive() external payable {}
}
