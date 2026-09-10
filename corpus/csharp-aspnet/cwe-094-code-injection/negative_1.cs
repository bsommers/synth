using System;
using System.Collections.Generic;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe094
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeCalculatorController : ControllerBase
    {
        private readonly Dictionary<string, Func<double, double, double>> _operations =
            new Dictionary<string, Func<double, double, double>>
            {
                { "add", (a, b) => a + b },
                { "subtract", (a, b) => a - b },
                { "multiply", (a, b) => a * b }
            };

        [HttpGet("calculate-safe")]
        public double Calculate([FromQuery] string operation, [FromQuery] double a, [FromQuery] double b)
        {
            if (_operations.TryGetValue(operation, out var fn))
            {
                return fn(a, b);
            }
            throw new NotSupportedException("Operation not allowed");
        }
    }
}
