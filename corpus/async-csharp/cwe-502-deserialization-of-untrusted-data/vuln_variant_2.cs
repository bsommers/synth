using System;
using System.Collections.Generic;
using System.IO;
using System.Runtime.Serialization;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe502
{
    public class VulnVariant2
    {
        public async IAsyncEnumerable<byte[]> StreamChunksAsync(Stream networkStream)
        {
            byte[] buffer = new byte[1024];
            int bytesRead;
            while ((bytesRead = await networkStream.ReadAsync(buffer, 0, buffer.Length)) > 0)
            {
                byte[] chunk = new byte[bytesRead];
                Array.Copy(buffer, chunk, bytesRead);
                yield return chunk;
            }
        }

        public async Task ProcessSerializedStreamAsync(Stream networkStream)
        {
            await foreach (var chunk in StreamChunksAsync(networkStream))
            {
                using (var ms = new MemoryStream(chunk))
                {
                    #pragma warning disable SYSLIB0011
                    var serializer = new NetDataContractSerializer();
                    // GOLD: CWE-502
                    serializer.Deserialize(ms);
                    #pragma warning restore SYSLIB0011
                }
            }
        }
    }
}
