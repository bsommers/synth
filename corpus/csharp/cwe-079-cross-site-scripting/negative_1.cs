using System;
using System.IO;
using System.Text.Encodings.Web;

namespace Synth.Corpus.Csharp.Cwe079
{
    public class Negative1
    {
        public void RenderGreetingSafe(string name, TextWriter writer)
        {
            string encodedName = HtmlEncoder.Default.Encode(name);
            string html = "<div>Hello, " + encodedName + "</div>";
            writer.Write(html);
        }
    }
}
