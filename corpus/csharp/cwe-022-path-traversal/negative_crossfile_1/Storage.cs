using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe022.NegativeCrossfile
{
    public class FileStorage
    {
        private readonly string _rootDir = "/var/storage/docs";

        public byte[] LoadBytes(string safeFilename)
        {
            string destination = Path.Combine(_rootDir, safeFilename);
            string fullPath = Path.GetFullPath(destination);
            if (!fullPath.StartsWith(Path.GetFullPath(_rootDir), StringComparison.OrdinalIgnoreCase))
            {
                throw new UnauthorizedAccessException("Path traversal");
            }
            return File.ReadAllBytes(fullPath);
        }
    }
}
