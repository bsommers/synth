package sanitizers

import (
	"html"
)

func HandleRender(rawUsername string) string {
	// Sanitizer Guard: Contextual HTML entity escaping
	safeName := html.EscapeString(rawUsername)
	// Dangerous sink: raw HTML response string
	return "<div>Welcome, " + safeName + "!</div>"
}
