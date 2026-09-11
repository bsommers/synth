using System;
using System.IO;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe079.Crossfile
{
    public class AsyncService
    {
        public async Task EmitAsync(string htmlPayload, TextWriter writer)
        {
            // GOLD: CWE-079
            await writer.WriteAsync(htmlPayload);
        }
    }
}
