using System;
using System.Text.RegularExpressions;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe020
{
    public class VulnInterproc1
    {
        private async Task<bool> CheckPatternAsync(string inputPattern)
        {
            await Task.Yield();
            // GOLD: CWE-020
            return Regex.IsMatch(inputPattern, "trusted\\.internal");
        }

        // SOURCE: CWE-020
        public async Task<bool> ValidateEndpointAsync(string untrustedHost)
        {
            return await CheckPatternAsync(untrustedHost);
        }
    }
}
