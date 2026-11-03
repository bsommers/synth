// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeStakingRewardInterproc2 {
    uint256 public constant MAX_REWARD_DELTA = 1_000_000 ether;
    mapping(address => uint256) public accruedRewards;

    function _creditCheckedReward(address staker, uint256 rewardDelta) internal {
        accruedRewards[staker] += rewardDelta;
    }

    function distributeMultiplierReward(address staker, uint256 baseReward) external {
        require(baseReward <= MAX_REWARD_DELTA, "Reward delta exceeds cap");
        _creditCheckedReward(staker, baseReward);
    }
}
