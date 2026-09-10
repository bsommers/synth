using System;

namespace Synth.Corpus.Csharp.Cwe094.NegativeCrossfile
{
    public class ExpressionEvaluator
    {
        public int EvaluateNumber(int n)
        {
            return checked(n * 2);
        }
    }
}
