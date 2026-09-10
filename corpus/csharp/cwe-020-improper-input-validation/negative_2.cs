using System;
using System.Text.RegularExpressions;

namespace Synth.Corpus.Csharp.Cwe020
{
    public class Negative2
    {
        // Demonstrates modern .NET Regex safety discipline.
        // Even when complex expressions are evaluated, specifying an explicit matchTimeout
        // (e.g. TimeSpan.FromSeconds(1)) prevents denial of service (ReDoS).
        private static readonly Regex SafePattern = new Regex(
            @"^([a-zA-Z0-9_\.-]+)@([a-zA-Z0-9\.-]+)\.([a-zA-Z\.]{2,6})$",
            RegexOptions.Compiled,
            TimeSpan.FromSeconds(1)
        );

        public bool ValidateEmailSafe(string input)
        {
            try
            {
                return SafePattern.IsMatch(input);
            }
            catch (RegexMatchTimeoutException)
            {
                return false;
            }
        }
    }
}
