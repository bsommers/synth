using System;
using System.IO;
using System.Runtime.Serialization.Formatters.Binary;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe502
{
    public class VulnInterproc1
    {
        private async Task<object> ExecuteBinaryDeserializeAsync(Stream dataStream)
        {
            return await Task.Run(() =>
            {
                #pragma warning disable SYSLIB0011
                var formatter = new BinaryFormatter();
                // GOLD: CWE-502
                return formatter.Deserialize(dataStream);
                #pragma warning restore SYSLIB0011
            });
        }

        // SOURCE: CWE-502
        public async Task<object> IngestUntrustedStateAsync(byte[] untrustedBytes)
        {
            using (var ms = new MemoryStream(untrustedBytes))
            {
                return await ExecuteBinaryDeserializeAsync(ms);
            }
        }
    }
}
