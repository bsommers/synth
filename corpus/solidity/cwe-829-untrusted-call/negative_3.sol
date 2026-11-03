// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeSelectorAllowlistedCall {
    address public immutable trustedOracle;
    bytes4 public constant GET_PRICE_SELECTOR = bytes4(keccak256("getLatestPrice(bytes32)"));

    constructor(address _oracle) {
        require(_oracle != address(0), "Zero oracle");
        trustedOracle = _oracle;
    }

    function queryPrice(bytes32 feedId) external view returns (uint256) {
        (bool ok, bytes memory data) = trustedOracle.staticcall(
            abi.encodeWithSelector(GET_PRICE_SELECTOR, feedId)
        );
        require(ok && data.length == 32, "Oracle query failed");
        return abi.decode(data, (uint256));
    }
}
