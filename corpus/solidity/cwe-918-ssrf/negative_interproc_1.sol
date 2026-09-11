// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeCallProxyInterproc1 {
    mapping(address => bool) public isTrusted;

    constructor(address initialTrusted) {
        isTrusted[initialTrusted] = true;
    }

    function _dispatchCall(address target, bytes memory data) internal returns (bytes memory) {
        (bool success, bytes memory returndata) = target.call(data);
        require(success, "Execution failed");
        return returndata;
    }

    function relayCall(address destination, bytes calldata payload) external returns (bytes memory) {
        require(isTrusted[destination], "Untrusted destination");
        return _dispatchCall(destination, payload);
    }
}
