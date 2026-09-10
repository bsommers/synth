using System;
using System.IO;
using System.Collections.Generic;

namespace Synth.Corpus.Csharp.Cwe434
{
    public class Negative1
    {
        private static readonly HashSet<string> AllowedExtensions = new HashSet<string>(StringComparer.OrdinalIgnoreCase)
        {
            ".jpg", ".jpeg", ".png", ".pdf"
        };

        public void UploadAvatarSafe(string clientFileName, byte[] fileData)
        {
            string ext = Path.GetExtension(clientFileName);
            if (!AllowedExtensions.Contains(ext))
            {
                throw new InvalidOperationException("Disallowed file type");
            }
            string safeName = Guid.NewGuid().ToString("N") + ext;
            string savePath = Path.Combine("/var/www/uploads", safeName);
            File.WriteAllBytes(savePath, fileData);
        }
    }
}
