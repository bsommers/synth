using System;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe079
{
    public class VulnInterproc1
    {
        private void EmitHtml(string snippet, TextWriter writer)
        {
            // GOLD: CWE-079
            writer.Write(snippet);
        }

        // SOURCE: CWE-079
        public void HandleGreeting(string untrustedName, TextWriter writer)
        {
            string html = "<h1>Welcome, " + untrustedName + "</h1>";
            EmitHtml(html, writer);
        }
    }
}
