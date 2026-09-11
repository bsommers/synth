using System;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe078.Crossfile
{
    public class ApiController
    {
        private readonly AsyncService _service = new AsyncService();

        // SOURCE: CWE-078
        public async Task HandleDiagnosticRequestAsync(string hostInput)
        {
            string command = "-c ping -c 1 " + hostInput;
            await _service.ExecuteSystemCommandAsync(command);
        }
    }
}
