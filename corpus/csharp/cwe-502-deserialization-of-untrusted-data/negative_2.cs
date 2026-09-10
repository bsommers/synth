using System;
using System.Text.Json;

namespace Synth.Corpus.Csharp.Cwe502
{
    public class UserPayload
    {
        public string Username { get; set; }
        public string Email { get; set; }
    }

    public class Negative2
    {
        // Demonstrates modern .NET System.Text.Json strongly-typed safe deserialization.
        // Unlike legacy BinaryFormatter or NetDataContractSerializer, System.Text.Json
        // binds solely to explicitly mapped schema properties without executing arbitrary type constructors.
        public UserPayload DeserializeJson(string jsonInput)
        {
            var options = new JsonSerializerOptions
            {
                PropertyNameCaseInsensitive = true,
                MaxDepth = 16
            };
            return JsonSerializer.Deserialize<UserPayload>(jsonInput, options);
        }
    }
}
