---
name: neovim-config
description: Set up, fix and learn Neovim and Vim, covering modal editing fundamentals (motions, text objects, operators, counts, the dot command, registers, macros), a Lua configuration (init.lua, options, keymaps, autocommands), plugin management with lazy.nvim, built-in LSP (vim.lsp.config and vim.lsp.enable, nvim-lspconfig, mason), completion (blink.cmp or nvim-cmp, built-in completion), Treesitter, fuzzy finding (Telescope, fzf-lua, snacks picker), formatting and linting (conform.nvim, nvim-lint), starter distributions (kickstart.nvim, LazyVim), debugging startup time and errors (:checkhealth, :messages, --startuptime), and learning paths for beginners. Use when someone is configuring Neovim, migrating from VS Code or Vimscript, fixing a broken config or LSP, or learning Vim motions.
---

# Neovim Configuration

## 1. Context

Neovim version (`nvim --version`: 0.11 brought `vim.lsp.config`/`vim.lsp.enable` and built-in completion improvements; newer releases keep changing APIs, so check `:help news`), OS and terminal, current config (fresh, kickstart.nvim, LazyVim, custom), languages they work in, and the exact error from `:messages` or `:checkhealth`.

## 2. Learning the editing language (beginners)

Vim commands compose: **operator + motion/text object**. `d` (delete), `c` (change), `y` (yank), `>` (indent) combined with motions (`w`, `b`, `e`, `}`, `f<char>`, `t<char>`, `gg`, `G`, `%`) and text objects (`iw`, `aw`, `i"`, `a(`, `it`, `ip`). Examples: `ciw` change word, `di"` delete inside quotes, `yap` yank paragraph, `>ip` indent paragraph. Counts (`3dd`), the dot command (`.`) to repeat, `u`/`Ctrl-r` undo/redo, visual mode (`v`, `V`, `Ctrl-v` block), search (`/pattern`, `n`, `*`), substitute (`:%s/old/new/gc`), registers (`"ayy`, `"+y` system clipboard), and macros (`qa … q`, `@a`, `@@`). Suggest `:Tutor` first, then one new habit per week.

## 3. A minimal Lua config

```lua
-- ~/.config/nvim/init.lua  (Windows: ~/AppData/Local/nvim/init.lua)
vim.g.mapleader = " "
vim.opt.number = true
vim.opt.relativenumber = true
vim.opt.expandtab = true
vim.opt.shiftwidth = 2
vim.opt.ignorecase = true
vim.opt.smartcase = true
vim.opt.clipboard = "unnamedplus"
vim.opt.undofile = true
vim.opt.termguicolors = true

vim.keymap.set("n", "<leader>w", "<cmd>write<cr>", { desc = "Save" })
vim.keymap.set("n", "<Esc>", "<cmd>nohlsearch<cr>")

-- Bootstrap lazy.nvim
local lazypath = vim.fn.stdpath("data") .. "/lazy/lazy.nvim"
if not (vim.uv or vim.loop).fs_stat(lazypath) then
  vim.fn.system({ "git", "clone", "--filter=blob:none", "--branch=stable",
    "https://github.com/folke/lazy.nvim.git", lazypath })
end
vim.opt.rtp:prepend(lazypath)

require("lazy").setup({
  { "nvim-treesitter/nvim-treesitter", branch = "main", lazy = false, build = ":TSUpdate" },
  { "neovim/nvim-lspconfig" },            -- provides default server configs
  { "mason-org/mason.nvim", opts = {} },  -- installs language servers
  { "stevearc/conform.nvim", opts = {
      formatters_by_ft = { lua = { "stylua" }, python = { "ruff_format" }, javascript = { "prettier" } },
      format_on_save = { timeout_ms = 1000, lsp_format = "fallback" },
  } },
  { "ibhagwan/fzf-lua", opts = {} },
})

-- LSP (Neovim 0.11+): nvim-lspconfig supplies configs; enable the servers you installed
vim.lsp.enable({ "lua_ls", "pyright", "ts_ls" })
vim.diagnostic.config({ virtual_text = true })   -- inline diagnostics are off by default since 0.11

-- Treesitter (main branch): install parsers, start highlighting per buffer
require("nvim-treesitter").install({ "lua", "python", "javascript", "typescript" })
vim.api.nvim_create_autocmd("FileType", {
  callback = function(args) pcall(vim.treesitter.start, args.buf) end,
})
vim.api.nvim_create_autocmd("LspAttach", {
  callback = function(args)
    local o = { buffer = args.buf }
    vim.keymap.set("n", "gd", vim.lsp.buf.definition, o)
    vim.keymap.set("n", "<leader>rn", vim.lsp.buf.rename, o)
    vim.keymap.set("n", "<leader>ca", vim.lsp.buf.code_action, o)
  end,
})
```
Neovim 0.11+ also ships default LSP keymaps (`grn` rename, `gra` code action, `grr` references, `K` hover, `[d`/`]d` diagnostics); check `:help lsp-defaults` before adding duplicates. nvim-treesitter's `main` branch (now the default) needs the `tree-sitter` CLI and a C compiler (the usual blocker on Windows). Mason package names differ from server names: `:MasonInstall lua-language-server pyright typescript-language-server`. fzf-lua needs the `fzf` binary installed. Repository names move occasionally (mason moved to `mason-org`): check READMEs.

## 4. Starting points

kickstart.nvim (single, well-commented file to learn from), LazyVim (full distribution with extras; customize via its spec), or a minimal custom config grown over time. Advise beginners to understand each plugin they add.

## 5. Completion, search, git, UI

Completion: blink.cmp or nvim-cmp (or built-in `vim.lsp.completion` in 0.11+). Fuzzy finding: Telescope, fzf-lua or snacks.nvim picker (files, grep with ripgrep, buffers, LSP symbols). Git: gitsigns.nvim, fugitive or lazygit/neogit. File navigation: oil.nvim or neo-tree. Keymap discovery: which-key.nvim.

## 6. Troubleshooting

- `:checkhealth` (and `:checkhealth vim.lsp`) for missing dependencies (ripgrep, compiler for Treesitter parsers, Node for some servers, Nerd Font for icons).
- `:messages` for errors; `:verbose map <key>` to see where a mapping is defined; `:verbose set option?` for options.
- LSP not attaching: server not installed or not on PATH, filetype not matched, no root marker (`.git`, `package.json`) found; `:checkhealth vim.lsp` shows status (`:LspInfo` is now just an alias for it).
- Slow startup: `nvim --startuptime startup.log`, `:Lazy profile`; lazy-load plugins by event/command/filetype.
- Isolate config problems with `nvim --clean`, or a minimal repro config with `NVIM_APPNAME=nvim-test nvim`.
- Deprecation warnings after updates: read `:help deprecated` and plugin changelogs; pin plugin versions with lazy-lock.json.

## Output

A working init.lua (or changes to theirs) with explanations, plugin specs for lazy.nvim, LSP/formatting setup for their languages, keymaps that don't clash, a learning plan for motions, and step-by-step troubleshooting with the exact commands to run.
