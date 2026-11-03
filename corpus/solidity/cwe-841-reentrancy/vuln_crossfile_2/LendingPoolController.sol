// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./CollateralPayoutEngine.sol";

contract LendingPoolController {
    mapping(address => uint256) public collateralShares;
    CollateralPayoutEngine public payoutEngine;

    constructor(address _engine) {
        payoutEngine = CollateralPayoutEngine(_engine);
    }

    // SOURCE: CWE-841
    function redeemCollateral(uint256 shareAmount) external {
        require(collateralShares[msg.sender] >= shareAmount, "Insufficient collateral");
        payoutEngine.sendCollateral(msg.sender, shareAmount);
        collateralShares[msg.sender] -= shareAmount;
    }
}
