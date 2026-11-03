// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract FeeScheduleInterproc2 {
    uint256 public protocolFeeBps;

    function _applyFeeBps(uint256 nextBps) internal {
        // GOLD: CWE-020
        protocolFeeBps = nextBps;
    }

    // SOURCE: CWE-020
    function updateFeeSchedule(uint256 requestedBps) external {
        _applyFeeBps(requestedBps);
    }
}
