using System;
using System.Collections.Generic;
using System.Text.RegularExpressions;
using System.Threading;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe020
{
    public class VulnVariant2
    {
        public async Task ValidateBatchInputsAsync(IEnumerable<string> inputs, CancellationToken ct)
        {
            await Parallel.ForEachAsync(inputs, ct, async (input, token) =>
            {
                await Task.Yield();
                // GOLD: CWE-020
                bool valid = Regex.IsMatch(input, @"^([a-zA-Z0-9]+)+$");
                if (!valid)
                {
                    throw new FormatException("Invalid token format");
                }
            });
        }
    }
}
