using System;
using System.Security.Cryptography;
using System.Text;

namespace Synth.Corpus.Csharp.Cwe287
{
    public class Negative1
    {
        public bool ValidateCredentialsSafe(byte[] providedHash, byte[] storedHash)
        {
            if (providedHash == null || storedHash == null || providedHash.Length != storedHash.Length)
            {
                return false;
            }
            return CryptographicOperations.FixedTimeEquals(providedHash, storedHash);
        }
    }
}
