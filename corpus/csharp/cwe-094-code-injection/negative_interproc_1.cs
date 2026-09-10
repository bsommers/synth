using System;
using System.Collections.Generic;

namespace Synth.Corpus.Csharp.Cwe094
{
    public class NegativeInterproc1
    {
        private static readonly Dictionary<string, Func<int, int>> CommandMap = new Dictionary<string, Func<int, int>>
        {
            { "double", x => x * 2 },
            { "square", x => x * x }
        };

        private int ExecuteMappedCommand(Func<int, int> fn, int value)
        {
            return fn(value);
        }

        public int ProcessUserExpression(string commandName, int value)
        {
            if (CommandMap.TryGetValue(commandName, out var action))
            {
                return ExecuteMappedCommand(action, value);
            }
            throw new ArgumentException("Unknown command");
        }
    }
}
