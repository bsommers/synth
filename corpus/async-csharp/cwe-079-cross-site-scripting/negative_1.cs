using System;
using System.IO;
using System.Net;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe079
{
    public class Negative1
    {
        public async Task RenderSafeGreetingAsync(string untrustedName, TextWriter writer)
        {
            string encoded = WebUtility.HtmlEncode(untrustedName);
            string html = "<div>Hello, " + encoded + "</div>";
            await writer.WriteAsync(html);
        }
    }
}
