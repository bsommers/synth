using System;

namespace Synth.Corpus.Csharp.Cwe269
{
    public class Negative1
    {
        private static bool _elevatedPrivileges = false;

        public void PerformPrivilegedTaskSafe()
        {
            _elevatedPrivileges = true;
            try
            {
                ExecuteSystemTask();
            }
            finally
            {
                _elevatedPrivileges = false;
            }
        }

        private void ExecuteSystemTask()
        {
            // Simulated workload
        }
    }
}
