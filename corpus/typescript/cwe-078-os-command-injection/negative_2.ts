import { execFileSync } from "child_process";

const IPV4_PATTERN = /^(?:\d{1,3}\.){3}\d{1,3}$/;

export function runTracerouteValidated(rawHost: string): string {
    const trimmed = rawHost.trim();
    if (!IPV4_PATTERN.test(trimmed)) {
        throw new Error("Invalid IPv4 target");
    }
    return execFileSync("/usr/bin/traceroute", ["-m", "4", "--", trimmed], {
        encoding: "utf-8",
        shell: false,
    });
}
