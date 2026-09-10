using System;

namespace Synth.Corpus.Csharp.Cwe078.Crossfile
{
    public class SystemController
    {
        private readonly SystemExecutor _executor = new SystemExecutor();

        // SOURCE: CWE-078
        public void HandleCommand(string userAction)
        {
            string cmd = "-c '/usr/local/bin/maintenance.sh " + userAction + "'";
            _executor.RunAction(cmd);
        }
    }
}
