# dotfiles

[config.toml](config.toml) selects what mise installs and configures.

- [agents/](agents/) contains shared instructions, skills, and references.
- [apps/](apps/) configures desktop applications.
- [tools/](tools/) configures command-line tools, shells, and runtimes.

Install [mise](https://mise.jdx.dev/getting-started.html) on macOS, then run the following commands.

```sh
git clone https://github.com/pcattori/dotfiles.git ~/dev/dotfiles

mkdir -p ~/.config/mise
ln -s ~/dev/dotfiles/config.toml ~/.config/mise/config.toml
mise dot apply
mise bootstrap
```
