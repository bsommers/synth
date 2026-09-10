using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe079
{
    public class VulnVariant2
    {
        public void RenderUserProfile(string bio, TextWriter writer)
        {
            string output = string.Format("<span class='bio'>{0}</span>", bio);
            // GOLD: CWE-079
            writer.WriteLine(output);
        }
    }
}
