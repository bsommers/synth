using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe434
{
    public class VulnVariant1
    {
        public void UploadAvatar(string clientFileName, byte[] fileData)
        {
            string savePath = Path.Combine("/var/www/uploads", clientFileName);
            // GOLD: CWE-434
            File.WriteAllBytes(savePath, fileData);
        }
    }
}
