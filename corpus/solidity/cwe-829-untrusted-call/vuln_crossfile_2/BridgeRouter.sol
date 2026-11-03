// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./BridgeAdapterInvoker.sol";

contract BridgeRouter {
    BridgeAdapterInvoker public invoker;

    constructor(address _invoker) {
        invoker = BridgeAdapterInvoker(_invoker);
    }

    // SOURCE: CWE-829
    function routeCrossChainMessage(address adapterTarget, bytes calldata messageBody) external {
        invoker.invokeAdapter(adapterTarget, messageBody);
    }
}
