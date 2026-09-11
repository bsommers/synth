// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract RewardVaultVariant3 {
    mapping(address => uint256) public rewards;
    mapping(address => bool) public claimed;

    function addReward(address user, uint256 amount) external payable {
        rewards[user] += amount;
    }

    function claimReward() external {
        uint256 reward = rewards[msg.sender];
        require(reward > 0 && !claimed[msg.sender], "Unavailable");

        // GOLD: CWE-841
        (bool success, ) = msg.sender.call{value: reward}("");
        require(success, "Failed");

        claimed[msg.sender] = true;
        rewards[msg.sender] = 0;
    }
}
