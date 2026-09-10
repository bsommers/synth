using System;

namespace Synth.Corpus.Csharp.Cwe798
{
    public class VulnVariant2
    {
        // GOLD: CWE-798
        private static readonly string ApiKey = "AKIAIOSFODNN7EXAMPLE_SECRET_KEY";

        public string GetAuthHeader()
        {
            return "Bearer " + ApiKey;
        }
    }
}
