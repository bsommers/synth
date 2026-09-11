using System;
using System.IO;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe079.Crossfile
{
    public class ApiController
    {
        private readonly AsyncService _service = new AsyncService();

        // SOURCE: CWE-079
        public async Task HandleCommentSubmissionAsync(string rawComment, TextWriter writer)
        {
            string outputHtml = "<p>" + rawComment + "</p>";
            await _service.EmitAsync(outputHtml, writer);
        }
    }
}
