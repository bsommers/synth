using System;
using System.Collections.Generic;

namespace Synth.Corpus.Csharp.Cwe094
{
    public class Negative1
    {
        private readonly Dictionary<string, Func<double, double, double>> _operations =
            new Dictionary<string, Func<double, double, double>>
            {
                { "add", (a, b) => a + b },
                { "subtract", (a, b) => a - b },
                { "multiply", (a, b) => a * b }
            };

        public double Calculate(string operation, double a, double b)
        {
            if (_operations.TryGetValue(operation, out var fn))
            {
                return fn(a, b);
            }
            throw new NotSupportedException("Operation not allowed");
        }
    }
}
