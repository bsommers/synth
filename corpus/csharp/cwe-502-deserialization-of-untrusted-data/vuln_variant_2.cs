using System;
using System.IO;
using System.Runtime.Serialization;

namespace Synth.Corpus.Csharp.Cwe502
{
    public class VulnVariant2
    {
        public object ReadComplexObject(Stream networkStream)
        {
            #pragma warning disable SYSLIB0011
            var serializer = new NetDataContractSerializer();
            // GOLD: CWE-502
            return serializer.Deserialize(networkStream);
            #pragma warning restore SYSLIB0011
        }
    }
}
