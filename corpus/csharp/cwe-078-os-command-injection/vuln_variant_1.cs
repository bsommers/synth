using System;
using System.Diagnostics;

namespace Synth.Corpus.Csharp.Cwe078
{
    public class VulnVariant1
    {
        public void ExecuteUserScript(string scriptPath)
        {
            // GOLD: CWE-078
            Process.Start("/bin/sh", "-c " + scriptPath);
        }
    }
}
