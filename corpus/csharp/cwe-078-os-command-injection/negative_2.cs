using System;
using System.Diagnostics;

namespace Synth.Corpus.Csharp.Cwe078
{
    public class Negative2
    {
        // Demonstrates modern .NET ProcessStartInfo.ArgumentList safe argument passing.
        // Even though untrusted user input is passed to the process, ArgumentList delegates
        // to execve directly without a shell interpreter, making command injection syntactically impossible.
        public void SafeExecuteTool(string userFilename)
        {
            var psi = new ProcessStartInfo
            {
                FileName = "/usr/bin/wc",
                UseShellExecute = false
            };
            psi.ArgumentList.Add("-l");
            psi.ArgumentList.Add(userFilename);
            Process.Start(psi);
        }
    }
}
