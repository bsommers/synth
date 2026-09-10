using System;
using System.Threading.Tasks;
using Microsoft.CodeAnalysis.CSharp.Scripting;

namespace Synth.Corpus.Csharp.Cwe094
{
    public class VulnVariant1
    {
        public async Task<object> ExecuteCalculation(string formula)
        {
            // GOLD: CWE-094
            return await CSharpScript.EvaluateAsync(formula);
        }
    }
}
