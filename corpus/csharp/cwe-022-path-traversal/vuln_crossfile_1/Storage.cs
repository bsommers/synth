using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe022.Crossfile
{
    public class FileStorage
    {
        private readonly string _rootDir = "/var/storage/docs";

        public byte[] LoadBytes(string destination)
        {
            // GOLD: CWE-022
            return File.ReadAllBytes(destination);
        }
    }
}
