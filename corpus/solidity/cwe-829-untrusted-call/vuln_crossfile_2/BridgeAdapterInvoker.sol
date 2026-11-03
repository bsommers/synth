// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract BridgeAdapterInvoker {
    function invokeAdapter(address targetContract, bytes calldata callBytes) external {
        // GOLD: CWE-829
        (bool ok, ) = targetContract.call(callBytes);
        require(ok, "Adapter invocation failed");
    }
}
