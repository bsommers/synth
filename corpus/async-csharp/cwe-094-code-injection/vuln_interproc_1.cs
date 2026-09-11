using System;
using System.Threading.Tasks;
using Microsoft.CodeAnalysis.CSharp.Scripting;

namespace Synth.Corpus.AsyncCsharp.Cwe094
{
    public class VulnInterproc1
    {
        private async Task<object> RunScriptInternalAsync(string codeSnippet)
        {
            // GOLD: CWE-094
            return await CSharpScript.EvaluateAsync(codeSnippet);
        }

        // SOURCE: CWE-094
        public async Task<object> ExecuteDynamicCodeAsync(string untrustedExpression)
        {
            string script = untrustedExpression;
            return await RunScriptInternalAsync(script);
        }
    }
}
