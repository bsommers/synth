// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafePaymentInterproc1 {
    function _executeCheckedCall(address payable to, uint256 amount) internal {
        (bool success, ) = to.call{value: amount}("");
        require(success, "Transfer failed");
    }

    function sendPayment(address payable recipient, uint256 amount) external {
        _executeCheckedCall(recipient, amount);
    }
}
