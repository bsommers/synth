using System;
using System.IO;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe022
{
    public class Negative1
    {
        private readonly string _baseDir = "/var/app/data";

        public async Task<string> ReadSafeFileAsync(string filename)
        {
            string fullPath = Path.GetFullPath(Path.Combine(_baseDir, filename));
            if (!fullPath.StartsWith(Path.GetFullPath(_baseDir) + Path.DirectorySeparatorChar))
            {
                throw new UnauthorizedAccessException("Access denied");
            }
            return await File.ReadAllTextAsync(fullPath);
        }
    }
}
