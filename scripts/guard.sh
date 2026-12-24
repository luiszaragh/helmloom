#!/bin/sh
# Entry point for every helmloom hook. Exits at once in chats that never used
# /orchestrate, otherwise hands the payload to guard.py.
# Usage: guard.sh main|subagent pre|post|fail   or   guard.sh end
state="${HELMLOOM_HOME:-$HOME/.claude/helmloom}"

if [ "$1" != main ] && [ -z "$(ls -A "$state/active" 2>/dev/null)" ]; then
	cat >/dev/null
	exit 0
fi

if command -v python3 >/dev/null 2>&1; then
	exec python3 -I "$(dirname "$0")/guard.py" "$@"
fi

# Without python3 nothing can be read or logged, so question anything that
# mentions a guarded word.
payload=$(cat)
[ "$2" = pre ] || exit 0
case "$payload" in
*push*|*merge*|*rm\ *|*delete*|*deploy*|*publish*|*destroy*)
	printf '%s\n' '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"ask","permissionDecisionReason":"helmloom guard: python3 is missing, so this command could not be checked or logged. Approve it?"}}' ;;
esac
