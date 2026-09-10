using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe079
{
    public class VulnVariant1
    {
        public void RenderGreeting(string name, TextWriter writer)
        {
            string html = "<div>Hello, " + name + "</div>";
            // GOLD: CWE-079
            writer.Write(html);
        }
    }
}
