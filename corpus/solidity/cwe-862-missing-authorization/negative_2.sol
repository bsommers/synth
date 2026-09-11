// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

abstract contract Ownable {
    address private _owner;

    modifier onlyOwner() {
        require(_owner == msg.sender, "Ownable: caller is not the owner");
        _;
    }

    constructor() {
        _owner = msg.sender;
    }

    function owner() public view returns (address) {
        return _owner;
    }
}

contract ProtectedTokenOwnable is Ownable {
    mapping(address => uint256) public balances;

    function mint(address to, uint256 amount) external onlyOwner {
        balances[to] += amount;
    }
}
