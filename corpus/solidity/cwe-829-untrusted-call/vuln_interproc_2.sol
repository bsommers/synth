// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract PluginExecutorInterproc2 {
    function _delegateToPlugin(address pluginImpl, bytes memory hookData) internal returns (bytes memory) {
        // GOLD: CWE-829
        (bool ok, bytes memory out) = pluginImpl.delegatecall(hookData);
        require(ok, "Delegatecall failed");
        return out;
    }

    // SOURCE: CWE-829
    function runPluginHook(address untrustedPlugin, bytes calldata hookPayload) external returns (bytes memory) {
        return _delegateToPlugin(untrustedPlugin, hookPayload);
    }
}
