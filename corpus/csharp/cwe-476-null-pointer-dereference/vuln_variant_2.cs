using System;

namespace Synth.Corpus.Csharp.Cwe476
{
    public class AccountSettings
    {
        public string Theme { get; set; }
    }

    public class VulnVariant2
    {
        public string ExtractThemeName(AccountSettings settings)
        {
            // Vulnerable: settings may be passed as null
            // GOLD: CWE-476
            return settings.Theme.ToUpper();
        }
    }
}
