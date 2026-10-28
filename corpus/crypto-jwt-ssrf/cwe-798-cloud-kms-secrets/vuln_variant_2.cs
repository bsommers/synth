using System;
using System.Text;

namespace Synth.Corpus.CryptoJwtSsrf.Cwe798
{
    public class VulnVariant2
    {
        // GOLD: CWE-798
        private const string JwtSecretKey = "hardcoded_jwt_signing_key_secret_value";

        public byte[] GetKeyBytes()
        {
            return Encoding.UTF8.GetBytes(JwtSecretKey);
        }
    }
}
