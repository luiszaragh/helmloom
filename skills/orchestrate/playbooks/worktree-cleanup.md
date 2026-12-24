# Worktree cleanup

Free up disk space from old git worktrees. This deletes things, so each step protects the user's work.

1. **Audit.** Record `df -h /`, then run `"${CLAUDE_PLUGIN_ROOT}/skills/orchestrate/scripts/worktree-audit.sh" [-b <base>] [repo]`. It changes nothing. It lists each worktree with its size, age, merge state, uncommitted work, pull request, last chat, and a suggested bucket. Use `-b origin/<branch>` when pull requests don't target the default branch.
2. **Treat the bucket as advice.** `safe` means merged and clean. It doesn't mean unused, so ask which chats are still active.
3. **Look closer** at `verify-recent-chat` rows and anything you doubt. Never remove a worktree a running session is using.
4. **Protect unsaved work.** `wip:N` means N changed files that exist nowhere else. Show the user those changes and leave the worktree alone unless they say otherwise. `scratch:N` means untracked files, so name them.
5. **Ask once**, listing every exact path you'd remove, its size, and why it's safe. Then run `git worktree remove <path>` for each. Use `--force` only on a path the user approved knowing it has changes. The branches stay, so commits are kept.
6. **Offer other space** only if asked: old iOS simulators, Xcode `DerivedData`, and package caches. These are separate deletes and need their own yes.

**Reply:** free space before and after, what you removed, and what you kept and why.
