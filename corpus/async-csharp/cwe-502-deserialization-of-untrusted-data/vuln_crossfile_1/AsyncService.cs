using System;
using System.IO;
using System.Runtime.Serialization.Formatters.Binary;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe502.Crossfile
{
    public class AsyncService
    {
        public async Task<object> UnpackObjectAsync(byte[] rawData)
        {
            return await Task.Run(() =>
            {
                using (var ms = new MemoryStream(rawData))
                {
                    #pragma warning disable SYSLIB0011
                    var formatter = new BinaryFormatter();
                    // GOLD: CWE-502
                    return formatter.Deserialize(ms);
                    #pragma warning restore SYSLIB0011
                }
            });
        }
    }
}
