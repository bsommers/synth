using System;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe094.Crossfile
{
    public class ApiController
    {
        private readonly AsyncService _service = new AsyncService();

        // SOURCE: CWE-094
        public async Task<object> HandleScriptEvaluationAsync(string rawScript)
        {
            return await _service.EvaluateCodeAsync(rawScript);
        }
    }
}
