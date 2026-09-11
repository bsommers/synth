// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeBeneficiaryInterproc1 {
    address public beneficiary;

    function _assignBeneficiary(address target) internal {
        beneficiary = target;
    }

    function updateBeneficiary(address newBeneficiary) external {
        require(newBeneficiary != address(0), "Invalid zero address");
        _assignBeneficiary(newBeneficiary);
    }
}
