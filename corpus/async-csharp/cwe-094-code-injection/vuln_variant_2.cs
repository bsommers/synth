using System;
using System.Collections.Generic;
using System.IO;
using System.Reflection;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe094
{
    public class VulnVariant2
    {
        public async IAsyncEnumerable<string> StreamMethodNamesAsync(StreamReader reader)
        {
            while (!reader.EndOfStream)
            {
                var line = await reader.ReadLineAsync();
                if (!string.IsNullOrEmpty(line))
                {
                    yield return line;
                }
            }
        }

        public async Task InvokeStreamedHandlersAsync(StreamReader reader, object target)
        {
            await foreach (var methodName in StreamMethodNamesAsync(reader))
            {
                Type t = target.GetType();
                // GOLD: CWE-094
                MethodInfo m = t.GetMethod(methodName);
                m?.Invoke(target, null);
            }
        }
    }
}
