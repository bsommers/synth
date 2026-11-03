// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeConfigurableRelayerSet {
    mapping(address => bool) public authorizedRelayers;
    address public immutable timelockAdmin;

    constructor(address _timelockAdmin, address[] memory initialRelayers) {
        require(_timelockAdmin != address(0), "Zero admin");
        timelockAdmin = _timelockAdmin;
        for (uint256 i = 0; i < initialRelayers.length; i++) {
            require(initialRelayers[i] != address(0), "Zero relayer");
            authorizedRelayers[initialRelayers[i]] = true;
        }
    }

    function setRelayer(address relayer, bool active) external {
        require(msg.sender == timelockAdmin, "Unauthorized");
        authorizedRelayers[relayer] = active;
    }
}
