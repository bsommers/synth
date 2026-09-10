using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe022
{
    public class VulnVariant1
    {
        private readonly string _baseDir = "/var/app/data";

        public string ReadUserFile(string filename)
        {
            string fullPath = Path.Combine(_baseDir, filename);
            // GOLD: CWE-022
            return File.ReadAllText(fullPath);
        }
    }
}
