// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeBoundedUint128Cast {
    uint128 public totalLocked;

    function recordLock(uint256 depositAmount) external {
        require(depositAmount <= type(uint128).max, "Downcast overflow");
        totalLocked += uint128(depositAmount);
    }
}
