using System;
using System.IO;
using System.Runtime.Serialization.Formatters.Binary;

namespace Synth.Corpus.Csharp.Cwe502
{
    public class VulnVariant1
    {
        public object UnserializePayload(Stream untrustedStream)
        {
            #pragma warning disable SYSLIB0011
            var formatter = new BinaryFormatter();
            // GOLD: CWE-502
            return formatter.Deserialize(untrustedStream);
            #pragma warning restore SYSLIB0011
        }
    }
}
