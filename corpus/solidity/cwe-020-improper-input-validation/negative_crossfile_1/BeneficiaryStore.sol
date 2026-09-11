// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeBeneficiaryStore {
    address public beneficiary;

    function setBeneficiary(address target) external {
        beneficiary = target;
    }
}
