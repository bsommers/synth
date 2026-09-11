// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./Disburser.sol";

contract PaymentRouter {
    Disburser public disburser;

    constructor(address _disburser) {
        disburser = Disburser(_disburser);
    }

    // SOURCE: CWE-252
    function forwardPayment(address payable target, uint256 amount) external {
        disburser.disburse(target, amount);
    }
}
