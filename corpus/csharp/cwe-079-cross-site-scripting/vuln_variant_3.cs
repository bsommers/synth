using System;
using System.Text;
using System.IO;

namespace Synth.Corpus.Csharp.Cwe079
{
    public class VulnVariant3
    {
        public void RenderComment(string commentText, TextWriter writer)
        {
            var sb = new StringBuilder();
            sb.Append("<div class='comment'>");
            sb.Append(commentText);
            sb.Append("</div>");
            // GOLD: CWE-079
            writer.Write(sb.ToString());
        }
    }
}
