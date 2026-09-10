using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe434
{
    public class VulnInterproc1
    {
        private void SaveUploadedFile(string destination, byte[] content)
        {
            // GOLD: CWE-434
            File.WriteAllBytes(destination, content);
        }

        // SOURCE: CWE-434
        public void HandleFileUpload(string filename, byte[] payload)
        {
            string dest = Path.Combine("/var/data/uploads", filename);
            SaveUploadedFile(dest, payload);
        }
    }
}
