// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

library ECDSA {
    function recover(bytes32 hash, uint8 v, bytes32 r, bytes32 s) internal pure returns (address) {
        address signer = ecrecover(hash, v, r, s);
        require(signer != address(0), "ECDSA: invalid signature");
        return signer;
    }
}

contract SafeSignatureAuth {
    address public trustedSigner;

    constructor(address _trustedSigner) {
        require(_trustedSigner != address(0), "Zero address");
        trustedSigner = _trustedSigner;
    }

    function verifyAndExecute(bytes32 hash, uint8 v, bytes32 r, bytes32 s) external view {
        address recovered = ECDSA.recover(hash, v, r, s);
        require(recovered == trustedSigner, "Unauthorized signer");
    }
}
