using System;

namespace Synth.Corpus.Csharp.Cwe094.NegativeCrossfile
{
    public class ExpressionParser
    {
        private readonly ExpressionEvaluator _evaluator = new ExpressionEvaluator();

        public int ParseAndRun(string input)
        {
            if (int.TryParse(input, out int parsed))
            {
                return _evaluator.EvaluateNumber(parsed);
            }
            throw new FormatException("Invalid numeric token");
        }
    }
}
