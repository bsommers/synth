// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./LedgerMath.sol";

contract TokenLedger {
    LedgerMath public mathHelper;
    mapping(address => uint256) public balances;

    constructor(address _mathHelper) {
        mathHelper = LedgerMath(_mathHelper);
    }

    // SOURCE: CWE-190
    function mint(address account, uint256 amount) external {
        balances[account] = mathHelper.addUnchecked(balances[account], amount);
    }
}
