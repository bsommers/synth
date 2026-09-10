using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe022
{
    public class NegativeInterproc1
    {
        private readonly string _baseDir = "/var/data/exports";

        private string ReadFromDisk(string safePath)
        {
            return File.ReadAllText(safePath);
        }

        public string HandleFileDownload(string rawFilename)
        {
            string cleanName = Path.GetFileName(rawFilename);
            string fullPath = Path.GetFullPath(Path.Combine(_baseDir, cleanName));
            if (!fullPath.StartsWith(Path.GetFullPath(_baseDir), StringComparison.OrdinalIgnoreCase))
            {
                throw new ArgumentException("Invalid path");
            }
            return ReadFromDisk(fullPath);
        }
    }
}
