using System;
using System.Collections.Generic;
using System.IO;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe079
{
    public class VulnVariant2
    {
        public async IAsyncEnumerable<string> StreamUserInputsAsync(StreamReader reader)
        {
            while (!reader.EndOfStream)
            {
                var line = await reader.ReadLineAsync();
                if (line != null)
                {
                    yield return line;
                }
            }
        }

        public async Task RenderUserFeedAsync(StreamReader reader, TextWriter writer)
        {
            await foreach (var comment in StreamUserInputsAsync(reader))
            {
                string htmlSnippet = "<span>Comment: " + comment + "</span>";
                // GOLD: CWE-079
                await writer.WriteAsync(htmlSnippet);
            }
        }
    }
}
