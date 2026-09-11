using System;
using System.IO;
using System.Text.Json;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe502
{
    public class UserPayload
    {
        public string Username { get; set; }
        public int RoleId { get; set; }
    }

    public class Negative1
    {
        public async Task<UserPayload> SafeDeserializeAsync(Stream jsonStream)
        {
            return await JsonSerializer.DeserializeAsync<UserPayload>(jsonStream);
        }
    }
}
