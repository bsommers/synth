// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract SafeCommitRevealOrder {
    mapping(address => bytes32) public commitments;
    mapping(address => uint256) public commitBlock;

    function commitOrder(bytes32 commitmentHash) external {
        commitments[msg.sender] = commitmentHash;
        commitBlock[msg.sender] = block.number;
    }

    function revealOrder(uint256 amount, bytes32 salt) external view returns (bool) {
        require(block.number >= commitBlock[msg.sender] + 2, "Reveal too early");
        bytes32 expected = keccak256(abi.encodePacked(msg.sender, amount, salt));
        require(commitments[msg.sender] == expected, "Invalid commitment reveal");
        return true;
    }
}
