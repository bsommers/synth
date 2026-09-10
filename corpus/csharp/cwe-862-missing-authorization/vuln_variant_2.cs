using System;

namespace Synth.Corpus.Csharp.Cwe862
{
    public class VulnVariant2
    {
        // Vulnerable: Modifies system setting without checking administrative privilege
        public void SetMaintenanceMode(bool enabled)
        {
            // GOLD: CWE-862
            ConfigService.SetSystemStatus("maintenance", enabled);
        }
    }

    internal static class ConfigService
    {
        public static void SetSystemStatus(string key, object val) { }
    }
}
