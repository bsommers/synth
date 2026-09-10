using System;
using System.Collections.Generic;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe094
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeExpressionController : ControllerBase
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

        [HttpGet("expression-safe")]
        public int ProcessUserExpression([FromQuery] string commandName, [FromQuery] int value)
        {
            if (CommandMap.TryGetValue(commandName, out var action))
            {
                return ExecuteMappedCommand(action, value);
            }
            throw new ArgumentException("Unknown command");
        }
    }
}
