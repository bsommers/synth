using System;

namespace Synth.Corpus.Csharp.Cwe362
{
    public class VulnVariant2
    {
        private int _availableBalance = 100;

        public bool Withdraw(int amount)
        {
            // Vulnerable: Check-then-act race condition without lock
            // GOLD: CWE-362
            if (_availableBalance >= amount)
            {
                _availableBalance -= amount;
                return true;
            }
            return false;
        }
    }
}
