using System;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe020
{
    public class NegativeInterproc1
    {
        private async Task<bool> CheckAllowedDomainAsync(string host)
        {
            await Task.Yield();
            return string.Equals(host, "api.trusted.internal", StringComparison.OrdinalIgnoreCase);
        }

        public async Task<bool> ValidateSafeEndpointAsync(string untrustedHost)
        {
            if (!Uri.CheckHostName(untrustedHost).Equals(UriHostNameType.Dns))
            {
                return false;
            }
            return await CheckAllowedDomainAsync(untrustedHost);
        }
    }
}
