// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./CallDispatcher.sol";

contract CallProxy {
    CallDispatcher public dispatcher;

    constructor(address _dispatcher) {
        dispatcher = CallDispatcher(_dispatcher);
    }

    // SOURCE: CWE-918
    function proxyCall(address destination, bytes calldata payload) external returns (bytes memory) {
        return dispatcher.dispatch(destination, payload);
    }
}
