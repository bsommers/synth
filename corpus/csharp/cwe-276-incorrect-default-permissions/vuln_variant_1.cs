using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe276
{
    public class VulnVariant1
    {
        // Vulnerable: Creates shared sensitive secret file with world-permissive sharing
        public FileStream CreateSecretFile(string path)
        {
            // GOLD: CWE-276
            return new FileStream(path, FileMode.Create, FileAccess.ReadWrite, FileShare.ReadWrite);
        }
    }
}
