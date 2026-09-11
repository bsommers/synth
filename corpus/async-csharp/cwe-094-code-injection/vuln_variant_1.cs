using System;
using System.Linq;
using System.Threading.Tasks;
using Microsoft.CodeAnalysis.CSharp.Scripting;

namespace Synth.Corpus.AsyncCsharp.Cwe094
{
    public class VulnVariant1
    {
        public async Task<object> ExecuteCalculationAsync(string formula)
        {
            // GOLD: CWE-094
            return await CSharpScript.EvaluateAsync(formula);
        }

        public async Task<object[]> ExecuteBatchCalculationsAsync(string[] formulas)
        {
            var tasks = formulas.Select(f => ExecuteCalculationAsync(f));
            return await Task.WhenAll(tasks);
        }
    }
}
