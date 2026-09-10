using System;

namespace Synth.Corpus.Csharp.Cwe190
{
    public class Negative1
    {
        public byte[] AllocateBufferSafe(int count, int itemSize)
        {
            checked
            {
                int totalSize = count * itemSize;
                return new byte[totalSize];
            }
        }
    }
}
