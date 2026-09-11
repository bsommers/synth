using System;
using System.IO;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe079
{
    public class VulnInterproc1
    {
        private async Task WriteResponseBufferAsync(string rawHtml, TextWriter writer)
        {
            // GOLD: CWE-079
            await writer.WriteAsync(rawHtml);
        }

        // SOURCE: CWE-079
        public async Task RenderUserProfileAsync(string untrustedName, TextWriter writer)
        {
            string html = "<h1>Profile: " + untrustedName + "</h1>";
            await WriteResponseBufferAsync(html, writer);
        }
    }
}
