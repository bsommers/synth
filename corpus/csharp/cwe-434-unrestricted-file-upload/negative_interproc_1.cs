using System;
using System.IO;
using System.Collections.Generic;

namespace Synth.Corpus.Csharp.Cwe434
{
    public class NegativeInterproc1
    {
        private static readonly HashSet<string> AllowedExtensions = new HashSet<string>(StringComparer.OrdinalIgnoreCase)
        {
            ".png", ".jpg"
        };

        private void SaveUploadedFile(string destination, byte[] content)
        {
            File.WriteAllBytes(destination, content);
        }

        public void HandleFileUpload(string filename, byte[] payload)
        {
            string ext = Path.GetExtension(filename);
            if (AllowedExtensions.Contains(ext))
            {
                string safeName = Guid.NewGuid().ToString("N") + ext;
                string dest = Path.Combine("/var/data/uploads", safeName);
                SaveUploadedFile(dest, payload);
            }
        }
    }
}
