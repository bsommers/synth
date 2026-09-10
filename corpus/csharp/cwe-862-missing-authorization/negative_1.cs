using System;
using System.Security.Claims;

namespace Synth.Corpus.Csharp.Cwe862
{
    public class Negative1
    {
        public void DeleteUserSafe(string targetUserId, ClaimsPrincipal caller)
        {
            if (caller == null || !caller.IsInRole("Administrator"))
            {
                throw new UnauthorizedAccessException("Administrator role required");
            }
            DatabaseService.RemoveUser(targetUserId);
        }
    }

    internal static class DatabaseService
    {
        public static void RemoveUser(string id) { }
    }
}
