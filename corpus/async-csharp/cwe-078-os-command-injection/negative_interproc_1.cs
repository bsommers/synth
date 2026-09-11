using System;
using System.Diagnostics;
using System.Text.RegularExpressions;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe078
{
    public class NegativeInterproc1
    {
        private async Task InvokeSafeProcessAsync(string safeArgument)
        {
            var psi = new ProcessStartInfo
            {
                FileName = "/usr/bin/id",
                UseShellExecute = false
            };
            psi.ArgumentList.Add("-u");
            psi.ArgumentList.Add(safeArgument);

            await Task.Run(() =>
            {
                using (var proc = Process.Start(psi))
                {
                    proc?.WaitForExit();
                }
            });
        }

        public async Task HandleUserRequestAsync(string untrustedUsername)
        {
            if (!Regex.IsMatch(untrustedUsername, "^[a-zA-Z0-9_-]+$"))
            {
                throw new ArgumentException("Invalid username");
            }
            await InvokeSafeProcessAsync(untrustedUsername);
        }
    }
}
