using System;

namespace Synth.Corpus.Csharp.Cwe863
{
    public class Document
    {
        public string Id { get; set; }
        public string OwnerId { get; set; }
        public string Content { get; set; }
    }

    public class VulnVariant2
    {
        // Vulnerable: Allows editing document without verifying ownership
        public void UpdateDocument(Document doc, string newContent, string callerUserId)
        {
            // GOLD: CWE-863
            doc.Content = newContent;
        }
    }
}
