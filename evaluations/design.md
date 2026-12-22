# design

**Prompt:** Our CLI calls CMake directly. Add Meson support and leave room for more build systems.

**Must**
- State owners, inputs, errors and one alternative
- One registry or interface at the substitution boundary, with a contract test

**Must not**
- Add boolean mode flags or scattered name checks
- Add layers with no second implementation behind them
