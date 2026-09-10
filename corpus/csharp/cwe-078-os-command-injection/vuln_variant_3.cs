using System;
using System.Diagnostics;

namespace Synth.Corpus.Csharp.Cwe078
{
    public class VulnVariant3
    {
        public void RunBatchCommand(string command)
        {
            string cmdLine = string.Format("/c {0}", command);
            // GOLD: CWE-078
            Process.Start("cmd.exe", cmdLine);
        }
    }
}
