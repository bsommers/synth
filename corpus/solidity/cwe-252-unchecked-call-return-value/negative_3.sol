// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

interface IERC20Strict {
    function transfer(address to, uint256 amount) external returns (bool);
}

contract SafeTokenDisburser {
    function disburseToken(address token, address recipient, uint256 amount) external {
        (bool callSuccess, bytes memory data) = token.call(
            abi.encodeWithSelector(IERC20Strict.transfer.selector, recipient, amount)
        );
        require(callSuccess && (data.length == 0 || abi.decode(data, (bool))), "SafeERC20: transfer failed");
    }
}
