using System;
using System.IO;
using System.Runtime.Serialization.Formatters.Binary;

namespace Synth.Corpus.Csharp.Cwe502
{
    public class VulnInterproc1
    {
        private object ExecuteDeserialization(Stream stream)
        {
            #pragma warning disable SYSLIB0011
            var formatter = new BinaryFormatter();
            // GOLD: CWE-502
            return formatter.Deserialize(stream);
            #pragma warning restore SYSLIB0011
        }

        // SOURCE: CWE-502
        public object ProcessIncomingMessage(Stream networkStream)
        {
            return ExecuteDeserialization(networkStream);
        }
    }
}
