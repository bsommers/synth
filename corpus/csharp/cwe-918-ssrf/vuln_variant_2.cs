using System;
using System.IO;
using System.Net;

namespace Synth.Corpus.Csharp.Cwe918
{
    public class VulnVariant2
    {
        public string DownloadWebhook(string endpoint)
        {
            #pragma warning disable SYSLIB0014
            // GOLD: CWE-918
            var request = WebRequest.Create(endpoint);
            using (var response = request.GetResponse())
            using (var reader = new StreamReader(response.GetResponseStream()))
            {
                return reader.ReadToEnd();
            }
            #pragma warning restore SYSLIB0014
        }
    }
}
