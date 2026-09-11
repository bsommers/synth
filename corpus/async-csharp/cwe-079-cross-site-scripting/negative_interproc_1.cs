using System;
using System.IO;
using System.Net;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe079
{
    public class NegativeInterproc1
    {
        private async Task WriteResponseBufferAsync(string safeContent, TextWriter writer)
        {
            await writer.WriteAsync(safeContent);
        }

        public async Task RenderSafeUserProfileAsync(string untrustedName, TextWriter writer)
        {
            string encoded = WebUtility.HtmlEncode(untrustedName);
            string html = "<h1>Profile: " + encoded + "</h1>";
            await WriteResponseBufferAsync(html, writer);
        }
    }
}
