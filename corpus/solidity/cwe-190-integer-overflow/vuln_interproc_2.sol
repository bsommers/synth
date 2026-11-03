// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract StakingRewardInterproc2 {
    mapping(address => uint256) public accruedRewards;

    function _creditUncheckedReward(address staker, uint256 rewardDelta) internal {
        unchecked {
            // GOLD: CWE-190
            accruedRewards[staker] += rewardDelta;
        }
    }

    // SOURCE: CWE-190
    function distributeMultiplierReward(address staker, uint256 baseReward) external {
        _creditUncheckedReward(staker, baseReward);
    }
}
