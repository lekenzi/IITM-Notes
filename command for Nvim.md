1. Leaving the terminal without killing it

Neovim's terminal has its own Terminal mode, where every key you type goes to the shell. To get back to Normal mode, press:

<C-\><C-n>      (Ctrl+\ then Ctrl+n)

From there you can move, scroll and switch windows as usual. The shell keeps running in the background. Only typing exit (or :bd!) kills it.

┌─────────────────────────────────────────────────────────┬────────────────────────────────────────┐
│                          Goal                           │             Keys / command             │
├─────────────────────────────────────────────────────────┼────────────────────────────────────────┤
│ Back to Normal mode                                     │ <C-\><C-n>                             │
├─────────────────────────────────────────────────────────┼────────────────────────────────────────┤
│ Run one Normal-mode command, then return to the         │ <C-\><C-o>                             │
│ terminal                                                │                                        │
├─────────────────────────────────────────────────────────┼────────────────────────────────────────┤
│ Move to another window                                  │ <C-\><C-n> then <C-w>h/j/k/l           │
├─────────────────────────────────────────────────────────┼────────────────────────────────────────┤
│ Hide the terminal window (shell keeps running)          │ :hide or :q from Normal mode           │
├─────────────────────────────────────────────────────────┼────────────────────────────────────────┤
│ Find the terminal again                                 │ :ls, then :b <number>, or :b term +    │
│                                                         │ Tab                                    │
├─────────────────────────────────────────────────────────┼────────────────────────────────────────┤
│ Type into the terminal again                            │ i or a                                 │
└─────────────────────────────────────────────────────────┴────────────────────────────────────────┘

Neovim has hidden on by default, so :q on a terminal window only closes the window. The buffer and its shell stay alive.

Easier mappings (<C-\><C-n> is awkward to type). Add these to init.lua:

-- Esc leaves terminal mode
vim.keymap.set('t', '<Esc>', [[<C-\><C-n>]])
-- Ctrl+h/j/k/l jumps straight out of the terminal to another window
vim.keymap.set('t', '<C-h>', [[<C-\><C-n><C-w>h]])
vim.keymap.set('t', '<C-j>', [[<C-\><C-n><C-w>j]])
vim.keymap.set('t', '<C-k>', [[<C-\><C-n><C-w>k]])
vim.keymap.set('t', '<C-l>', [[<C-\><C-n><C-w>l]])

Mapping <Esc> has one catch: programs inside the terminal that use Esc (vim inside the shell, fzf, and so on) won't get it anymore. If that bothers you, map <Esc><Esc> instead.

2. Splits with exact sizes

Height is counted in lines and width in columns.

Opening a split at a set size

:split            " horizontal split (stacked, one on top of the other)
:vsplit           " vertical split (side by side)
:15split          " horizontal split, 15 lines tall
:80vsplit         " vertical split, 80 columns wide
:15split | term   " 15-line terminal at the top
:botright 12split | term   " 12-line terminal across the bottom (like an IDE)
:vert 60split | term       " 60-column terminal on the side

Resizing an existing split

┌────────────────────────────┬────────────────────────────────────────────┐
│          Command           │                   Effect                   │
├────────────────────────────┼────────────────────────────────────────────┤
│ :resize 20                 │ set height to 20 lines                     │
├────────────────────────────┼────────────────────────────────────────────┤
│ :resize +5 / :resize -5    │ grow / shrink the height by 5              │
├────────────────────────────┼────────────────────────────────────────────┤
│ :vertical resize 80        │ set width to 80 columns                    │
├────────────────────────────┼────────────────────────────────────────────┤
│ :vertical resize +10       │ widen by 10                                │
├────────────────────────────┼────────────────────────────────────────────┤
│ 20<C-w>_                   │ set height to 20 (count before the keys)   │
├────────────────────────────┼────────────────────────────────────────────┤
│ 80<C-w>|                   │ set width to 80                            │
├────────────────────────────┼────────────────────────────────────────────┤
│ 5<C-w>+ / 5<C-w>-          │ taller / shorter by 5                      │
├────────────────────────────┼────────────────────────────────────────────┤
│ 10<C-w>> / 10<C-w><        │ wider / narrower by 10                     │
├────────────────────────────┼────────────────────────────────────────────┤
│ <C-w>=                     │ make all splits equal                      │
├────────────────────────────┼────────────────────────────────────────────┤
│ <C-w>_ / <C-w>| (no count) │ make this split as tall / wide as possible │
└────────────────────────────┴────────────────────────────────────────────┘

Showing line numbers in a terminal buffer

Neovim turns line numbers off in terminals. To turn them on for the current one, run :setlocal number relativenumber.

A typical workflow: run :botright 12split | term, run your tests, press <Esc> (with the mapping above), then <C-w>k to go back to your code. The tests keep running below.

✻ Churned for 19s · done 11:41 AM