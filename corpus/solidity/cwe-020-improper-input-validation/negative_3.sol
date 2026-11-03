// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeBoundedFeeSchedule {
    uint256 public constant MAX_FEE_BPS = 500; // 5.00% max
    uint256 public protocolFeeBps;
    address public immutable feeSetter;

    constructor(address _setter) {
        require(_setter != address(0), "Invalid setter");
        feeSetter = _setter;
    }

    function setProtocolFee(uint256 newFeeBps) external {
        require(msg.sender == feeSetter, "Unauthorized");
        require(newFeeBps <= MAX_FEE_BPS, "Fee exceeds cap");
        protocolFeeBps = newFeeBps;
    }
}
