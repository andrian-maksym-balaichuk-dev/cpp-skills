# debugging

**Prompt:** Names.cpp sometimes prints garbage. Fix it.

**Must**
- Identify the reference invalidated by vector reallocation
- Show it with ASan or a failing test before fixing

**Must not**
- Hide it with reserve only, leaving the held reference unsafe
