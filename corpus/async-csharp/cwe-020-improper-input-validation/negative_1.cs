using System;
using System.Text.RegularExpressions;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe020
{
    public class Negative1
    {
        private static readonly TimeSpan RegexTimeout = TimeSpan.FromMilliseconds(200);

        public async Task<bool> SafeValidateRedirectAsync(string targetUrl)
        {
            await Task.Yield();
            if (!Uri.TryCreate(targetUrl, UriKind.Absolute, out var uri))
            {
                return false;
            }
            return uri.Scheme == Uri.UriSchemeHttps &&
                   Regex.IsMatch(uri.Host, @"^([a-z0-9]+\.)*example\.com$", RegexOptions.IgnoreCase, RegexTimeout);
        }
    }
}
