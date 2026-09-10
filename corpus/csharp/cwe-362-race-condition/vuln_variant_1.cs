using System;
using System.Threading.Tasks;

namespace Synth.Corpus.Csharp.Cwe362
{
    public class VulnVariant1
    {
        private static int _sharedCounter = 0;

        public void IncrementCounterConcurrently()
        {
            Task.Run(() =>
            {
                // Vulnerable: Unsynchronized concurrent modification
                // GOLD: CWE-362
                _sharedCounter++;
            });
        }
    }
}
