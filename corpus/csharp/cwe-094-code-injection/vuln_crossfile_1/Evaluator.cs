using System;
using System.Threading.Tasks;
using Microsoft.CodeAnalysis.CSharp.Scripting;

namespace Synth.Corpus.Csharp.Cwe094.Crossfile
{
    public class ExpressionEvaluator
    {
        public async Task<object> EvaluateFormula(string code)
        {
            // GOLD: CWE-094
            return await CSharpScript.EvaluateAsync(code);
        }
    }
}
