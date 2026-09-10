using System;

namespace Synth.Corpus.Csharp.Cwe022.Crossfile
{
    public class FileHandler
    {
        private readonly FileStorage _storage = new FileStorage();

        // SOURCE: CWE-022
        public byte[] DownloadDocument(string userPath)
        {
            string fullPath = "/var/storage/docs/" + userPath;
            return _storage.LoadBytes(fullPath);
        }
    }
}
