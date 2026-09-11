// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract HardcodedSecretVariant2 {
    // GOLD: CWE-798
    string private constant ADMIN_SECRET_PIN = "SyntheticSuperSecretKey2026";

    function unlockAdmin(string calldata providedPin) external pure returns (bool) {
        return keccak256(bytes(providedPin)) == keccak256(bytes(ADMIN_SECRET_PIN));
    }
}
