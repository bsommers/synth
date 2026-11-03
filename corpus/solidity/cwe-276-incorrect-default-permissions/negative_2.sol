// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafePrivateTreasuryConfig {
    uint256 private _reserveRatioBps;
    address public immutable governor;

    constructor(address _governor) {
        require(_governor != address(0), "Zero governor");
        governor = _governor;
    }

    function _setReserveRatio(uint256 newRatioBps) private {
        _reserveRatioBps = newRatioBps;
    }

    function updateReserveRatio(uint256 newRatioBps) external {
        require(msg.sender == governor, "Only governor");
        require(newRatioBps <= 10_000, "Invalid ratio");
        _setReserveRatio(newRatioBps);
    }
}
