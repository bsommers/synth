// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeAllowlistCall {
    mapping(address => bool) public allowedTargets;

    constructor(address[] memory _targets) {
        for (uint256 i = 0; i < _targets.length; i++) {
            allowedTargets[_targets[i]] = true;
        }
    }

    function execute(address target, bytes calldata data) external returns (bytes memory) {
        require(allowedTargets[target], "Target not allowed");
        (bool success, bytes memory returndata) = target.call(data);
        require(success, "Call failed");
        return returndata;
    }
}
