using System;
using System.Linq;
using System.Text.RegularExpressions;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe020
{
    public class VulnVariant1
    {
        public async Task<bool> ValidateUrlAsync(string targetUrl)
        {
            await Task.Yield();
            // GOLD: CWE-020
            return Regex.IsMatch(targetUrl, "example\\.com");
        }

        public async Task<bool[]> ValidateUrlsAsync(string[] urls)
        {
            var tasks = urls.Select(u => ValidateUrlAsync(u));
            return await Task.WhenAll(tasks);
        }
    }
}
