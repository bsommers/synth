using System;
using System.Threading.Tasks;
using Microsoft.CodeAnalysis.CSharp.Scripting;

namespace Synth.Corpus.AsyncCsharp.Cwe094.Crossfile
{
    public class AsyncService
    {
        public async Task<object> EvaluateCodeAsync(string expression)
        {
            // GOLD: CWE-094
            return await CSharpScript.EvaluateAsync(expression);
        }
    }
}
