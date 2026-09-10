using System;
using System.Diagnostics;

namespace Synth.Corpus.Csharp.Cwe078.Crossfile
{
    public class SystemExecutor
    {
        public void RunAction(string cmd)
        {
            // GOLD: CWE-078
            Process.Start("/bin/bash", cmd);
        }
    }
}
