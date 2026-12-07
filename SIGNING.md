# Commit signing

Commits and tags in this repository are signed with an SSH key.

Turn signing on in your clone:

    git config gpg.format ssh
    git config user.signingkey ~/.ssh/id_ed25519.pub
    git config commit.gpgsign true
    git config tag.gpgsign true

Check a commit: git log --show-signature -1
