// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./BeneficiaryStore.sol";

contract BeneficiaryController {
    BeneficiaryStore public store;

    constructor(address _store) {
        store = BeneficiaryStore(_store);
    }

    // SOURCE: CWE-020
    function routeBeneficiary(address newTarget) external {
        store.setBeneficiary(newTarget);
    }
}
