// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./BeneficiaryStore.sol";

contract SafeBeneficiaryController {
    SafeBeneficiaryStore public store;

    constructor(address _store) {
        store = SafeBeneficiaryStore(_store);
    }

    function routeBeneficiary(address newTarget) external {
        require(newTarget != address(0), "Invalid zero address");
        store.setBeneficiary(newTarget);
    }
}
