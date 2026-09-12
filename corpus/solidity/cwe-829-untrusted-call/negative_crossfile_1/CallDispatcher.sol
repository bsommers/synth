// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeCallDispatcher {
    function dispatch(address target, bytes memory data) external returns (bytes memory) {
        (bool success, bytes memory returndata) = target.call(data);
        require(success, "Call failed");
        return returndata;
    }
}
