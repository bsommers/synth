// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract CollateralPayoutEngine {
    function sendCollateral(address borrower, uint256 weiAmount) external {
        // GOLD: CWE-841
        (bool sent, ) = borrower.call{value: weiAmount}("");
        require(sent, "Collateral payout failed");
    }
}
