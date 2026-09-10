using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe022
{
    public class VulnVariant2
    {
        private readonly string _storageRoot = "/mnt/storage/reports";

        public FileStream OpenReportStream(string reportName)
        {
            string targetPath = _storageRoot + "/" + reportName;
            // GOLD: CWE-022
            return new FileStream(targetPath, FileMode.Open, FileAccess.Read);
        }
    }
}
