// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract RoyaltyPayoutInterproc2 {
    function _dispatchUncheckedRoyalty(address payable creator, uint256 royaltyWei) internal {
        // GOLD: CWE-252
        creator.send(royaltyWei);
    }

    // SOURCE: CWE-252
    function settleCreatorRoyalty(address payable creator, uint256 amountWei) external {
        _dispatchUncheckedRoyalty(creator, amountWei);
    }
}
