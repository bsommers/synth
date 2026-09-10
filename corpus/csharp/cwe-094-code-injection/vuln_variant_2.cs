using System;
using System.Reflection;

namespace Synth.Corpus.Csharp.Cwe094
{
    public class VulnVariant2
    {
        public object InvokeHandler(string typeName, string methodName, object target)
        {
            Type t = Type.GetType(typeName);
            // GOLD: CWE-094
            MethodInfo m = t.GetMethod(methodName);
            return m.Invoke(target, null);
        }
    }
}
