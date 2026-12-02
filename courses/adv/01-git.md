# Git for coursework and teamwork

[ADV index](README.md) · Git lecture, pp. 4–37

Use Git to record changes, collaborate on separate branches, and recover a known version. A working tree holds your local files. The staging area holds what will go into the next commit. A commit records that snapshot locally. Pushing sends commits to a remote repository such as GitHub.

## Add a note on a branch

Run this from the root of an existing clone that already has a main branch.

```bash
git switch main
git pull --ff-only
git switch -c add-adv-note
# Create or edit courses/adv/my-note.md.
git status
git add courses/adv/my-note.md
git diff --staged
git commit -m "Add ADV practice note"
git push -u origin add-adv-note
```

Open a pull request on GitHub and review the diff. If a merge reports a conflict, inspect `git status`, read both changes in the affected file, edit the desired final version, and stage the resolved file. Then complete the merge with `git commit` if Git prompts for it.

## Commands to remember

| Job | Command |
| --- | --- |
| Clone or initialize a repo | `git clone URL` or `git init` |
| See what changed | `git status` and `git diff` |
| Rename or remove a tracked file | `git mv old new` or `git rm file` |
| Browse commits | `git log --oneline` |
| Restore one file from a known commit | `git restore --source COMMIT -- path/to/file` |
| Undo a shared commit with a new commit | `git revert COMMIT` |
| Temporarily set aside tracked changes | `git stash`, then `git stash apply` |
| Ignore future untracked files matching a pattern | Add the pattern to `.gitignore` |

For the class example on Git teamwork, see pp. 36–37. Keep commits focused so teammates can review and merge them more easily.
