using System;

namespace Synth.Corpus.Csharp.Cwe078.NegativeCrossfile
{
    public class SystemController
    {
        private readonly SystemExecutor _executor = new SystemExecutor();

        public void HandleCommand(string userAction)
        {
            if (userAction == "start" || userAction == "stop" || userAction == "restart")
            {
                _executor.RunAction(userAction);
            }
        }
    }
}
