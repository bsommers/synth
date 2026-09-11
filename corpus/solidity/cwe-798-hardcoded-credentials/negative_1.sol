// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract DynamicKeyAuthSafe {
    address public immutable adminAddress;

    constructor(address _admin) {
        require(_admin != address(0), "Zero address");
        adminAddress = _admin;
    }

    function checkAdmin(address candidate) external view returns (bool) {
        return candidate == adminAddress;
    }
}
