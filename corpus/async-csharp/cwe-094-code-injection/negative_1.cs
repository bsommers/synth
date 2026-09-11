using System;
using System.Collections.Generic;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe094
{
    public class Negative1
    {
        private static readonly Dictionary<string, Func<double, double, double>> SafeOperations =
            new Dictionary<string, Func<double, double, double>>
            {
                { "add", (a, b) => a + b },
                { "sub", (a, b) => a - b },
                { "mul", (a, b) => a * b },
            };

        public async Task<double> ExecuteSafeCalculationAsync(string operation, double x, double y)
        {
            await Task.Yield();
            if (!SafeOperations.TryGetValue(operation, out var opFunc))
            {
                throw new InvalidOperationException("Unsupported operation");
            }
            return opFunc(x, y);
        }
    }
}
