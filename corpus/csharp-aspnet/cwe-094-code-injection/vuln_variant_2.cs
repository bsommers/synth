using System;
using System.Reflection;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe094
{
    [ApiController]
    [Route("api/[controller]")]
    public class HandlerController : ControllerBase
    {
        [HttpGet("invoke")]
        public object InvokeHandler([FromQuery] string typeName, [FromQuery] string methodName)
        {
            Type t = Type.GetType(typeName);
            var target = Activator.CreateInstance(t);
            // GOLD: CWE-094
            MethodInfo m = t.GetMethod(methodName);
            return m.Invoke(target, null);
        }
    }
}
