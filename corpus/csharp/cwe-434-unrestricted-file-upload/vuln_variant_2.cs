using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe434
{
    public class VulnVariant2
    {
        public void ProcessUploadedAttachment(string userSuppliedName, Stream fileStream)
        {
            string target = "/var/www/attachments/" + userSuppliedName;
            // GOLD: CWE-434
            using (var fs = new FileStream(target, FileMode.Create))
            {
                fileStream.CopyTo(fs);
            }
        }
    }
}
