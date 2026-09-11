using System;
using System.Collections.Generic;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe094
{
    public class NegativeInterproc1
    {
        private static readonly HashSet<string> AllowedActions = new HashSet<string> { "status", "version", "ping" };

        private async Task<string> DispatchInternalAsync(string verifiedAction)
        {
            await Task.Yield();
            return "Executed: " + verifiedAction;
        }

        public async Task<string> ProcessActionAsync(string untrustedAction)
        {
            if (!AllowedActions.Contains(untrustedAction))
            {
                throw new ArgumentException("Action not permitted");
            }
            return await DispatchInternalAsync(untrustedAction);
        }
    }
}
