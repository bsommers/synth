using System;

namespace Synth.Corpus.Csharp.Cwe190
{
    public class VulnVariant1
    {
        public byte[] AllocateBuffer(int count, int itemSize)
        {
            unchecked
            {
                // GOLD: CWE-190
                int totalSize = count * itemSize;
                return new byte[totalSize];
            }
        }
    }
}
