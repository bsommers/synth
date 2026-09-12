// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract CallProxyInterproc1 {
    function _dispatchCall(address target, bytes memory data) internal returns (bytes memory) {
        // GOLD: CWE-829
        (bool success, bytes memory returndata) = target.call(data);
        require(success, "Execution failed");
        return returndata;
    }

    // SOURCE: CWE-829
    function relayCall(address destination, bytes calldata payload) external returns (bytes memory) {
        return _dispatchCall(destination, payload);
    }
}
