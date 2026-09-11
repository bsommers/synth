// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./Disburser.sol";

contract SafePaymentRouter {
    SafeDisburser public disburser;

    constructor(address _disburser) {
        disburser = SafeDisburser(_disburser);
    }

    function forwardPayment(address payable target, uint256 amount) external {
        disburser.disburse(target, amount);
    }
}
