using System;
using System.Text;

namespace Synth.Corpus.CryptoJwtSsrf.Cwe798
{
    public class Negative2
    {
        public byte[] GetKeyBytesSafe()
        {
            string secret = Environment.GetEnvironmentVariable("SIGNING_KEY");
            if (string.IsNullOrEmpty(secret))
            {
                throw new InvalidOperationException("SIGNING_KEY environment variable not set");
            }
            return Encoding.UTF8.GetBytes(secret);
        }
    }
}
