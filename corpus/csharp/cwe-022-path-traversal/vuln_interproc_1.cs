using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe022
{
    public class VulnInterproc1
    {
        private string ReadFromDisk(string resolvedPath)
        {
            // GOLD: CWE-022
            return File.ReadAllText(resolvedPath);
        }

        // SOURCE: CWE-022
        public string HandleFileDownload(string rawFilename)
        {
            string path = Path.Combine("/var/data/exports", rawFilename);
            return ReadFromDisk(path);
        }
    }
}
