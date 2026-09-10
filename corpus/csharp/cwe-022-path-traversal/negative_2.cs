using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe022
{
    public class Negative2
    {
        private readonly string _baseDir = "/var/app/data";

        // Demonstrates canonical .NET path resolution and prefix-bounding discipline.
        // Path.GetFullPath resolves relative dots (../), and checking StartsWith
        // guarantees that the resolved target cannot escape the intended directory root.
        public string ReadUserFileSafe(string untrustedFilename)
        {
            string candidatePath = Path.Combine(_baseDir, untrustedFilename);
            string fullPath = Path.GetFullPath(candidatePath);

            string normalizedBase = Path.GetFullPath(_baseDir);
            if (!fullPath.StartsWith(normalizedBase + Path.DirectorySeparatorChar, StringComparison.OrdinalIgnoreCase))
            {
                throw new UnauthorizedAccessException("Path traversal attempt detected");
            }

            return File.ReadAllText(fullPath);
        }
    }
}
