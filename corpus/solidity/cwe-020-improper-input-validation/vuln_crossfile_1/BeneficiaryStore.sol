// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract BeneficiaryStore {
    address public beneficiary;

    function setBeneficiary(address target) external {
        // GOLD: CWE-020
        beneficiary = target;
    }
}
