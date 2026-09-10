using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe276
{
    public class VulnVariant2
    {
        // Vulnerable: Creates temporary credential storage with unrestricted access
        public void CreateSharedTempFolder(string dirPath)
        {
            // GOLD: CWE-276
            Directory.CreateDirectory(dirPath);
        }
    }
}
