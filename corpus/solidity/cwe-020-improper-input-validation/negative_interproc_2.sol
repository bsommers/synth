// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeFeeScheduleInterproc2 {
    uint256 public constant MAX_FEE_BPS = 500;
    uint256 public protocolFeeBps;

    function _applyFeeBps(uint256 nextBps) internal {
        protocolFeeBps = nextBps;
    }

    function updateFeeSchedule(uint256 requestedBps) external {
        require(requestedBps <= MAX_FEE_BPS, "Fee BPS exceeds protocol ceiling");
        _applyFeeBps(requestedBps);
    }
}
