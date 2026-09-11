using System;
using System.IO;
using System.Linq;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe079
{
    public class VulnVariant1
    {
        public async Task RenderMessageAsync(string userMessage, TextWriter writer)
        {
            string html = "<div>User: " + userMessage + "</div>";
            // GOLD: CWE-079
            await writer.WriteAsync(html);
        }

        public async Task RenderAllMessagesAsync(string[] messages, TextWriter writer)
        {
            var tasks = messages.Select(msg => RenderMessageAsync(msg, writer));
            await Task.WhenAll(tasks);
        }
    }
}
