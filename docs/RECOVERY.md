# Recovery playbook

Find your situation and run the commands in order. Copy commit IDs from the
output; `HEAD@{n}` numbers shift after every command.

## 1. Someone force-pushed over a branch
Your clone keeps the old commits until you pull. Fetch, read the old ID, push it back:

    git fetch origin
    # prints: + <good-id>...<bad-id> <branch> -> origin/<branch> (forced update)
    git push --force-with-lease origin <good-id>:<branch>

`main` refuses force pushes from everyone, admins included. To repair `main`,
an admin allows force pushes, pushes, then turns them off again.

## 2. I ran git reset --hard and lost commits
The commits still exist; only the branch moved back.

    git reflog
    # the line under "reset: moving to ..." holds the lost tip
    git branch rescue <id>

Lost commits stay in the reflog for 30 days by default. Uncommitted changes
that `reset --hard` threw away are gone for good.

## 3. I committed a secret
1. Revoke or rotate the secret first. Once pushed, treat it as stolen.
2. Not pushed yet: `git reset --soft HEAD~1`, remove the file, commit again.
3. Pushed: rewrite every branch and tag in a fresh mirror clone.

    git clone --mirror git@github.com:devopscourse-cbc/git-30-day-challenge.git cleanup.git
    cd cleanup.git
    git filter-repo --replace-refs delete-no-add --invert-paths --path .env.secret
    git push --force --mirror origin

GitHub refuses the `refs/pull/*` refs (read-only); old pull requests and cached
views need GitHub Support. Every teammate clones again: a pull into an old
clone brings the secret back.

## 4. I deleted a branch I needed
`git branch -D` printed the tip: `Deleted branch <name> (was <id>)`.

    git branch <name> <id>

No message at hand? In `git reflog`, the tip is the line under
"checkout: moving from <name> to ...". On GitHub, open the branch's closed
pull request and click Restore branch.

## 5. A merge, rebase or cherry-pick went wrong

    git merge --abort
    git rebase --abort
    git cherry-pick --abort

Each puts the branch back where it was before the command started.
`git reset --hard HEAD` does not end a rebase, and it throws away uncommitted work.
