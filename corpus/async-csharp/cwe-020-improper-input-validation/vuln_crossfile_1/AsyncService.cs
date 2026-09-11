using System;
using System.Text.RegularExpressions;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe020.Crossfile
{
    public class AsyncService
    {
        public async Task<bool> VerifyHostAsync(string hostInput)
        {
            await Task.Yield();
            // GOLD: CWE-020
            return Regex.IsMatch(hostInput, "portal\\.corp");
        }
    }
}
