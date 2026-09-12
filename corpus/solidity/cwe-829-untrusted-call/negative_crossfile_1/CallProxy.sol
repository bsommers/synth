// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./CallDispatcher.sol";

contract SafeCallProxy {
    SafeCallDispatcher public dispatcher;
    mapping(address => bool) public allowedTargets;

    constructor(address _dispatcher, address[] memory _targets) {
        dispatcher = SafeCallDispatcher(_dispatcher);
        for (uint256 i = 0; i < _targets.length; i++) {
            allowedTargets[_targets[i]] = true;
        }
    }

    function proxyCall(address destination, bytes calldata payload) external returns (bytes memory) {
        require(allowedTargets[destination], "Target not allowed");
        return dispatcher.dispatch(destination, payload);
    }
}
