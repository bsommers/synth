using System;
using System.Threading;

namespace Synth.Corpus.Csharp.Cwe362
{
    public class Negative1
    {
        private readonly object _syncLock = new object();
        private int _availableBalance = 100;

        public bool WithdrawSafe(int amount)
        {
            lock (_syncLock)
            {
                if (_availableBalance >= amount)
                {
                    _availableBalance -= amount;
                    return true;
                }
                return false;
            }
        }
    }
}
