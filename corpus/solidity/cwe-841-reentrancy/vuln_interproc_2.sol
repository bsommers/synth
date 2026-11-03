// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract EscrowRefundInterproc2 {
    mapping(bytes32 => uint256) public escrowDeposits;

    function _payoutEscrow(address payee, uint256 refundAmount) internal {
        // GOLD: CWE-841
        (bool ok, ) = payee.call{value: refundAmount}("");
        require(ok, "Refund call failed");
    }

    // SOURCE: CWE-841
    function claimEscrowRefund(bytes32 escrowId) external {
        uint256 deposited = escrowDeposits[escrowId];
        require(deposited > 0, "Nothing to refund");
        _payoutEscrow(msg.sender, deposited);
        escrowDeposits[escrowId] = 0;
    }
}
