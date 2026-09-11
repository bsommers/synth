// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeFixedTargetCall {
    address public immutable trustedTarget;

    constructor(address _trustedTarget) {
        require(_trustedTarget != address(0), "Zero address");
        trustedTarget = _trustedTarget;
    }

    function execute(bytes calldata data) external returns (bytes memory) {
        (bool success, bytes memory returndata) = trustedTarget.call(data);
        require(success, "Call failed");
        return returndata;
    }
}
