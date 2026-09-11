// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract WalletPermissionsVariant1 {
    address public owner;

    // GOLD: CWE-276
    function initWallet(address newOwner) public {
        owner = newOwner;
    }
}
