using System;
using System.IO;
using System.Linq;
using System.Runtime.Serialization.Formatters.Binary;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe502
{
    public class VulnVariant1
    {
        public async Task<object> DeserializePayloadAsync(byte[] payload)
        {
            return await Task.Run(() =>
            {
                using (var ms = new MemoryStream(payload))
                {
                    #pragma warning disable SYSLIB0011
                    var formatter = new BinaryFormatter();
                    // GOLD: CWE-502
                    return formatter.Deserialize(ms);
                    #pragma warning restore SYSLIB0011
                }
            });
        }

        public async Task<object[]> DeserializeAllAsync(byte[][] payloads)
        {
            var tasks = payloads.Select(p => DeserializePayloadAsync(p));
            return await Task.WhenAll(tasks);
        }
    }
}
