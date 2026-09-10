using System;
using System.IO;
using System.Text.Encodings.Web;

namespace Synth.Corpus.Csharp.Cwe079
{
    public class NegativeInterproc1
    {
        private void EmitSafeHtml(string safeSnippet, TextWriter writer)
        {
            writer.Write(safeSnippet);
        }

        public void HandleGreeting(string untrustedName, TextWriter writer)
        {
            string encoded = HtmlEncoder.Default.Encode(untrustedName);
            string html = "<h1>Welcome, " + encoded + "</h1>";
            EmitSafeHtml(html, writer);
        }
    }
}
