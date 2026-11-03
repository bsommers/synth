// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeRoyaltyPayoutInterproc2 {
    function _dispatchCheckedRoyalty(address payable creator, uint256 royaltyWei) internal returns (bool) {
        (bool sent, ) = creator.call{value: royaltyWei}("");
        return sent;
    }

    function settleCreatorRoyalty(address payable creator, uint256 amountWei) external {
        require(creator != address(0), "Invalid creator");
        bool ok = _dispatchCheckedRoyalty(creator, amountWei);
        require(ok, "Royalty payout failed");
    }
}
