using System;
using System.Threading.Tasks;
using Microsoft.CodeAnalysis.CSharp.Scripting;

namespace Synth.Corpus.Csharp.Cwe094
{
    public class VulnInterproc1
    {
        private async Task<object> RunScriptAsync(string snippet)
        {
            // GOLD: CWE-094
            return await CSharpScript.EvaluateAsync(snippet);
        }

        // SOURCE: CWE-094
        public async Task<object> ProcessUserExpression(string expression)
        {
            return await RunScriptAsync(expression);
        }
    }
}
