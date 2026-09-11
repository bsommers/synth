using System;
using System.Collections.Generic;
using System.IO;
using System.Threading;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe079
{
    public class VulnVariant3
    {
        public async Task RenderBatchCardsAsync(IEnumerable<string> cardTitles, TextWriter writer, CancellationToken ct)
        {
            await Parallel.ForEachAsync(cardTitles, ct, async (title, token) =>
            {
                string cardHtml = "<div class='card'>" + title + "</div>";
                // GOLD: CWE-079
                await writer.WriteAsync(cardHtml);
            });
        }
    }
}
