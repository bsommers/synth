// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

library SafeMath {
    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a, "SafeMath: addition overflow");
        return c;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) return 0;
        uint256 c = a * b;
        require(c / a == b, "SafeMath: multiplication overflow");
        return c;
    }
}

contract SafeTokenVaultSafeMath {
    using SafeMath for uint256;
    mapping(address => uint256) public balances;

    function deposit(uint256 amount) external {
        balances[msg.sender] = balances[msg.sender].add(amount);
    }
}
