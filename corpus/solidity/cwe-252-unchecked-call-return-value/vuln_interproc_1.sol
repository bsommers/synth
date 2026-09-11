// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract PaymentInterproc1 {
    function _executeRawCall(address payable to, uint256 amount) internal {
        // GOLD: CWE-252
        to.call{value: amount}("");
    }

    // SOURCE: CWE-252
    function sendPayment(address payable recipient, uint256 amount) external {
        _executeRawCall(recipient, amount);
    }
}
