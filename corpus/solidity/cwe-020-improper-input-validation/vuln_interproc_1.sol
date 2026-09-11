// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract BeneficiaryInterproc1 {
    address public beneficiary;

    function _assignBeneficiary(address target) internal {
        // GOLD: CWE-020
        beneficiary = target;
    }

    // SOURCE: CWE-020
    function updateBeneficiary(address newBeneficiary) external {
        _assignBeneficiary(newBeneficiary);
    }
}
