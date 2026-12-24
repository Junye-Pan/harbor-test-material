# Material for tests of Harbor

Small, fixed things that tests of [Harbor](https://github.com/harbor-framework/harbor) jobs point at:

| What | Where |
| --- | --- |
| A skill that knows one word | `skills/word-of-the-day` |
| An agent without a model. It speaks the Agent Client Protocol and writes the file that Harbor's `hello-world` task asks for | `agent/` |
| Images that hold one word each, `ghcr.io/junye-pan/harbor-test-material:late-1` to `:late-4` | `images/`, made by the workflow "Images" when somebody starts it |
| Copies of the official images `ubuntu:24.04` and `python:3.13-slim`, as `:ubuntu-24.04` and `:python-3.13-slim`, so that a test does not meet the limits of the big registries | the same workflow |

Nothing here is of use for anything else.
