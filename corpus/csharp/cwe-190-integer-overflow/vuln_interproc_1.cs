using System;

namespace Synth.Corpus.Csharp.Cwe190
{
    public class VulnInterproc1
    {
        private byte[] CreateArray(int totalElements)
        {
            unchecked
            {
                // GOLD: CWE-190
                int byteCount = totalElements * 4;
                return new byte[byteCount];
            }
        }

        // SOURCE: CWE-190
        public byte[] HandleAllocation(int untrustedCount)
        {
            return CreateArray(untrustedCount);
        }
    }
}
