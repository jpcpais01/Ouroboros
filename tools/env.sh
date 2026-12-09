# source tools/env.sh : puts Lean (elan) on PATH and defines short aliases for the council's tools.
export PATH="$HOME/.elan/bin:$PATH"
OUROBOROS_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export OUROBOROS_ROOT
alias numcheck="python3 $OUROBOROS_ROOT/tools/numcheck.py"
alias symcheck="python3 $OUROBOROS_ROOT/tools/symcheck.py"
alias dimcheck="python3 $OUROBOROS_ROOT/tools/dimcheck.py"
alias leancheck="python3 $OUROBOROS_ROOT/tools/leancheck.py"
alias transcript="python3 $OUROBOROS_ROOT/tools/transcript.py"
alias notebook="python3 $OUROBOROS_ROOT/tools/notebook.py"
