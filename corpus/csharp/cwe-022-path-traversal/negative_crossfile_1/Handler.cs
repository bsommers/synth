using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe022.NegativeCrossfile
{
    public class FileHandler
    {
        private readonly FileStorage _storage = new FileStorage();

        public byte[] DownloadDocument(string userPath)
        {
            string cleanFilename = Path.GetFileName(userPath);
            return _storage.LoadBytes(cleanFilename);
        }
    }
}
