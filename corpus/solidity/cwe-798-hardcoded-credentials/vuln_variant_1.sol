// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract HardcodedKeyVariant1 {
    // GOLD: CWE-798
    bytes32 public constant RELAYER_PRIVATE_KEY = bytes32(0x4c0883a69102937d6231471b5dbb6204fe5129617082792ae468d01a3f3608a9);

    function getRelayerKey() external pure returns (bytes32) {
        return RELAYER_PRIVATE_KEY;
    }
}
