"""Tests for scripts/guard.py. Run: python3 -m unittest discover tests"""

import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import guard  # noqa: E402

GUARD = os.path.join(ROOT, "scripts", "guard.sh")


def git(cwd, *args):
    subprocess.run(("git", "-C", cwd, "-c", "user.name=t", "-c", "user.email=t@example.com") + args,
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


class RepoCase(unittest.TestCase):
    """A repo with branches main and feat, checked out on feat."""

    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.repo = os.path.join(cls.temp.name, "app")
        os.mkdir(cls.repo)
        git(cls.repo, "init", "-b", "main")
        git(cls.repo, "commit", "--allow-empty", "-m", "start")
        git(cls.repo, "switch", "-c", "feat")

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def verdict(self, command):
        found = guard.classify_text(command, guard.Context(self.repo))
        asked = sorted({f.kind for f in found if f.verdict == "ask"})
        return "ask " + ",".join(asked) if asked else ("free" if found else "quiet")

    def check(self, expected, commands):
        for command in commands:
            with self.subTest(command=command):
                self.assertEqual(self.verdict(command), expected)


class Pushes(RepoCase):
    def test_working_branch_is_free(self):
        self.check("free", [
            "git push", "git push -u origin feat", "git push origin HEAD", "git push -u origin HEAD 2>&1 | tail -3",
            "git push origin refs/heads/feat", "git add -A && git commit -m 'x' && git push",
            "git switch -c other && git push -u origin other", "gh pr create --title 'Delete old rows' --body 'rm things'",
        ])

    def test_protected_or_forced_asks(self):
        self.check("ask push", [
            "git push origin main", "git push origin HEAD:main", "git push origin feat:refs/heads/master",
            "git switch main && git push", "git checkout main; git push", "git push --force", "git push -f origin feat",
            "git push --force-with-lease", "git push origin +feat", "git push --tags", "git push origin \"$BRANCH\"",
            "git push --all", "git -C . push origin main", "git -c push.default=matching push origin main",
        ])

    def test_redirects_are_not_branch_names(self):
        self.check("ask push", [
            "git switch main && git push origin 2>&1", "git switch main && git push 2>&1 | tail -3",
            "git switch main && git push origin >out.txt 2>&1", "git switch main && git push origin &> out.txt",
            "git switch main && git push origin > out.txt", "git push origin 2>/dev/null main",
        ])
        found = guard.classify_text("git push -u origin feat 2>&1", guard.Context(self.repo))
        self.assertEqual([f.why for f in found], ["pushes feat"])

    def test_file_checkout_does_not_change_the_branch(self):
        self.check("ask push", ["git switch main && git checkout notes.txt && git push"])

    def test_renaming_or_shadowing_main_asks(self):
        self.check("ask push", [
            "git branch -M main && git push", "git branch -m feat main; git push", "(git switch main && git push)",
            "git checkout -B main && git push", "git push origin $(git branch --show-current)", "bash -lc 'git push origin main'",
            "if git diff --quiet; then git push origin main; fi", "cd .. && git -C app push origin main",
        ])

    def test_pushing_a_tag_by_name_asks(self):
        self.check("ask push", ["git tag v1 && git push origin v1", "git tag -a v2 -m 'two' && git push origin v2"])

    def test_deleting_a_remote_branch_asks(self):
        self.check("ask delete", ["git push origin --delete feat", "git push origin :feat", "git push -d origin feat"])


class Merges(RepoCase):
    def test_asks(self):
        self.check("ask merge", [
            "gh pr merge 12 --squash", "gh pr merge --auto", "git switch main && git merge feat",
            "gh api -X PUT repos/o/r/pulls/3/merge", "gh -R o/r pr merge 3",
            "gh api graphql -f query='mutation { mergePullRequest(input: {}) { clientMutationId } }'",
        ])

    def test_updating_a_working_branch_is_quiet(self):
        self.check("quiet", ["git merge main", "git merge --abort", "git rebase main", "git pull"])


class Deletes(RepoCase):
    def test_asks(self):
        self.check("ask delete", [
            "rm a.txt", "rm -rf build", "\\rm a", "/bin/rm a", "sudo rm a", "sudo -u root rm a", "cd x && rm a",
            "FOO=1 rm a", "env A=1 rm a", "timeout 5 rm a", "ls | xargs rm", "ls | xargs -n 1 rm -f", "rmdir x",
            "find . -name '*.tmp' -delete", "find . -name x -exec rm {} \\;", "bash -c 'rm a'", "echo $(rm a)",
            "echo `rm a`", "if true; then rm a; fi", "for f in *; do rm \"$f\"; done", "git rm a.txt", "git clean -fd",
            "git branch -D feat", "git branch -d feat", "git worktree remove ../x", "git worktree prune",
            "git stash drop", "git reset --hard HEAD~1", "git checkout -- .", "git restore .", "git tag -d v1",
            "gh repo delete o/r --yes", "gh api -X DELETE repos/o/r", "curl -X DELETE https://x.dev/1",
            "psql -c 'DROP TABLE users'", "echo 'delete from users' | psql app", "psql app <<'EOF'\ndrop table a;\nEOF",
            "python3 -c 'import shutil; shutil.rmtree(\"x\")'", "python3 - <<'EOF'\nimport os\nos.remove('a')\nEOF",
            "node -e 'fs.rmSync(\"x\")'", "npx rimraf dist", "docker volume rm x", "docker system prune -f",
            "kubectl delete pod x", "terraform destroy", "aws s3 rm s3://b/k", "rsync -a --delete a/ b/",
            "mv a.txt ~/.Trash/", "bash <<'EOF'\nrm a\nEOF", "npx prisma migrate reset", "ssh host 'rm -rf /srv/x'",
            "docker-compose down -v", "npm run db:reset", "make clean", "perl -e 'unlink \"a\"'", "diff <(rm a) b",
            "case x in x) rm a;; esac", "f() { rm a; }; f", "rm a &", "find . | while read f; do rm \"$f\"; done",
        ])

    def test_lookalikes_are_quiet(self):
        self.check("quiet", [
            "echo 'rm -rf /'", "grep -rn 'rm -rf' .", "git commit -m 'rm old files; git push origin main'",
            "git commit -m \"$(cat <<'EOF'\nDon't rm files\n\ngit push origin main\nEOF\n)\"",
            "cat > notes.md <<'EOF'\nrm -rf x\nEOF", "docker run --rm img", "npm run format", "git clean -nd",
            "git rm --cached a", "git restore --staged .", "git checkout -- a.txt", "ls # rm a", "# rm a\nls",
            "git log --oneline", "npm run confirm", "git branch --list 'd*'", "find . -name '*.py'", "python3 rm.py",
            "command -v rm", "which rm", "npm install rimraf --save-dev", "cat deploy.sh", "jq '.delete' f.json",
            "git checkout main -- cart.py", "docker compose down", "git diff > out.patch", "psql -c 'select * from deleted_users'",
            "rg 'rm ' src", "npm test -- --grep 'delete'", "git reset --soft HEAD~1", "mv a b",
        ])


class DeploysAndMessages(RepoCase):
    def test_deploys_ask(self):
        self.check("ask deploy", [
            "vercel", "vercel --prod", "npx vercel deploy", "netlify deploy --prod", "npm publish", "npm run deploy",
            "yarn deploy:prod", "make release", "terraform apply", "kubectl apply -f x.yml", "docker push o/i",
            "gh release create v1", "gh workflow run deploy.yml", "gh repo create o/r --public", "./scripts/deploy.sh",
        ])

    def test_messages_ask(self):
        self.check("ask message", [
            "gh pr comment 3 -b hi", "gh issue create -t a -b b", "gh pr review 3 --approve",
            "curl -d '{}' https://hooks.slack.com/services/x", "gh api repos/o/r/issues/1/comments -f body=hi",
        ])

    def test_reads_are_quiet(self):
        self.check("quiet", [
            "vercel logs x", "vercel dev", "npm test", "npm run build", "kubectl get pods", "terraform plan",
            "gh pr view 3", "gh pr checks", "gh api repos/o/r/pulls", "curl https://x.dev", "make test",
        ])

    def test_unreadable_command_asks_only_when_risky(self):
        self.check("ask unclear", ["rm 'a"])
        self.check("quiet", ["echo it's fine"])


class Tools(unittest.TestCase):
    def test_tool_names(self):
        kinds = lambda name: [f.kind for f in guard.classify_tool(name)]
        self.assertEqual(kinds("mcp__slack__send_message"), ["message"])
        self.assertEqual(kinds("mcp__github__merge_pull_request"), ["merge"])
        self.assertEqual(kinds("mcp__db__deleteRow"), ["delete"])
        self.assertEqual(kinds("mcp__docs__read_comments"), [])
        self.assertEqual(kinds("mcp__mail__search_sent_and_delete_history"), [])
        self.assertEqual(kinds("mcp__browser__navigate"), [])


class Masking(unittest.TestCase):
    def test_secrets_are_hidden(self):
        for secret, command in [
            ("ghp_abcdefghijklmnop1234", "git push https://x:ghp_abcdefghijklmnop1234@github.com/o/r feat"),
            ("hunter22", "PGPASSWORD=hunter22 psql -c 'drop table a'"),
            ("hunter22", "deploy --password hunter22"),
            ("s3cr3tvalue", "curl -H 'Authorization: Bearer s3cr3tvalue' -X DELETE https://x.dev"),
            ("s3cr3tvalue", "curl -X DELETE 'https://x.dev?api_key=s3cr3tvalue&b=1'"),
        ]:
            with self.subTest(command=command):
                self.assertNotIn(secret, guard.mask(command))

    def test_ordinary_text_survives(self):
        for command in ["git push -u origin feat/token-refresh", "rm -rf build dist", "gh pr merge 12 --squash"]:
            self.assertEqual(guard.mask(command), command)


class EndToEnd(RepoCase):
    """Drives guard.sh the way Claude Code does."""

    def setUp(self):
        self.home = tempfile.TemporaryDirectory()
        self.addCleanup(self.home.cleanup)
        self.env = dict(os.environ, HELMLOOM_HOME=self.home.name)

    def hook(self, *args, **payload):
        body = {"session_id": "s1", "cwd": self.repo, "tool_name": "Bash", "tool_use_id": "t1"}
        command = payload.pop("command", None)
        if command:
            body["tool_input"] = {"command": command}
        body.update(payload)
        done = subprocess.run([GUARD] + list(args), input=json.dumps(body), env=self.env,
                              stdout=subprocess.PIPE, universal_newlines=True, check=True)
        return json.loads(done.stdout)["hookSpecificOutput"]["permissionDecision"] if done.stdout.strip() else None

    def log(self):
        path = os.path.join(self.home.name, "activity.jsonl")
        if not os.path.exists(path):
            return []
        with open(path) as lines:
            return [json.loads(line) for line in lines]

    def test_silent_until_orchestrate_runs(self):
        self.assertIsNone(self.hook("subagent", "pre", command="rm a", agent_id="a1"))
        self.assertEqual(self.log(), [])

    def test_covers_subagents_of_that_chat_only(self):
        self.hook("main", "pre", command="ls")
        self.assertEqual(self.hook("subagent", "pre", command="rm a", agent_id="a1", agent_type="helmloom:coder"), "ask")
        self.assertIsNone(self.hook("subagent", "pre", command="rm a", agent_id="a1", session_id="s2"))
        self.assertEqual([e["agent"] for e in self.log()], ["helmloom:coder"])

    def test_main_chat_is_not_questioned_twice(self):
        self.assertEqual(self.hook("main", "pre", command="rm a"), "ask")
        self.assertIsNone(self.hook("subagent", "pre", command="rm a"))
        self.assertEqual(len(self.log()), 1)

    def test_spawning_an_agent_switches_it_on(self):
        self.hook("main", "pre", tool_name="Agent", tool_input={"prompt": "x"})
        self.assertEqual(self.hook("subagent", "pre", command="gh pr merge 1", agent_id="a1"), "ask")

    def test_log_records_question_and_outcome(self):
        self.hook("main", "pre", command="git push -u origin feat")
        self.hook("main", "post", command="git push -u origin feat")
        self.hook("main", "pre", command="rm a", tool_use_id="t2")
        self.assertEqual([(e["event"], e["action"]) for e in self.log()],
                         [("free", ["push"]), ("ran", ["push"]), ("asked", ["delete"])])
        self.assertEqual(os.stat(os.path.join(self.home.name, "activity.jsonl")).st_mode & 0o777, 0o600)
        shown = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "guard.py"), "show", "s1"],
                               env=self.env, stdout=subprocess.PIPE, universal_newlines=True).stdout
        self.assertIn("push | no question needed | ran", shown)
        self.assertIn("delete | asked you | did not run", shown)

    def test_other_tools_that_run_commands_are_covered(self):
        for tool in ("Monitor", "mcp__terminal__run_in_terminal"):
            self.assertEqual(self.hook("main", "pre", tool_name=tool, command="rm a"), "ask")
            self.assertIsNone(self.hook("main", "pre", tool_name=tool, command="ls"))

    def test_ends_with_the_chat(self):
        self.hook("main", "pre", command="ls")
        self.hook("end")
        self.assertIsNone(self.hook("subagent", "pre", command="rm a", agent_id="a1"))

    def test_broken_payload_asks(self):
        done = subprocess.run([GUARD, "main", "pre"], input="not json", env=self.env,
                              stdout=subprocess.PIPE, universal_newlines=True)
        self.assertIn('"ask"', done.stdout)


if __name__ == "__main__":
    unittest.main()
