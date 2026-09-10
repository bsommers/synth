using System;
using System.Threading.Tasks;

namespace Synth.Corpus.Csharp.Cwe094.Crossfile
{
    public class ExpressionParser
    {
        private readonly ExpressionEvaluator _evaluator = new ExpressionEvaluator();

        // SOURCE: CWE-094
        public async Task<object> ParseAndRun(string input)
        {
            return await _evaluator.EvaluateFormula(input);
        }
    }
}
