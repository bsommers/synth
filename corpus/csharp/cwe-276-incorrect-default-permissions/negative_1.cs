using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe276
{
    public class Negative1
    {
        public FileStream CreateSecretFileSafe(string path)
        {
            // Restrictive: FileShare.None prevents other processes from reading or writing
            return new FileStream(path, FileMode.Create, FileAccess.ReadWrite, FileShare.None);
        }
    }
}
