using System;

namespace Synth.Corpus.Csharp.Cwe269
{
    public class VulnVariant1
    {
        private static bool _elevatedPrivileges = false;

        // Vulnerable: Fails to drop elevated privileges if an exception occurs
        public void PerformPrivilegedTask()
        {
            _elevatedPrivileges = true;
            // GOLD: CWE-269
            ExecuteSystemTask();
            _elevatedPrivileges = false;
        }

        private void ExecuteSystemTask()
        {
            throw new InvalidOperationException("Failure during privileged operation");
        }
    }
}
