// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./LedgerMath.sol";

contract SafeTokenLedger {
    SafeLedgerMath public mathHelper;
    mapping(address => uint256) public balances;

    constructor(address _mathHelper) {
        mathHelper = SafeLedgerMath(_mathHelper);
    }

    function mint(address account, uint256 amount) external {
        balances[account] = mathHelper.addChecked(balances[account], amount);
    }
}
