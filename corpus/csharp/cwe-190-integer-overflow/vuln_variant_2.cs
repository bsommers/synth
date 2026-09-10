using System;

namespace Synth.Corpus.Csharp.Cwe190
{
    public class VulnVariant2
    {
        public int ComputeCredits(int currentCredits, int bonus)
        {
            unchecked
            {
                // GOLD: CWE-190
                return currentCredits + bonus;
            }
        }
    }
}
