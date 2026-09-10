using System;

namespace Synth.Corpus.Csharp.Cwe190
{
    public class NegativeInterproc1
    {
        private byte[] CreateArray(int totalElements)
        {
            checked
            {
                int byteCount = totalElements * 4;
                return new byte[byteCount];
            }
        }

        public byte[] HandleAllocation(int untrustedCount)
        {
            if (untrustedCount <= 0 || untrustedCount > 1024 * 1024)
            {
                throw new ArgumentOutOfRangeException(nameof(untrustedCount));
            }
            return CreateArray(untrustedCount);
        }
    }
}
