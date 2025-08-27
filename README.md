# crewai_flow_with_ollama

## Project purpose
This repository demonstrates an integration example between CrewAI and Ollama to run a model locally.

## Prerequisites
- Operating system: Windows, macOS or Linux
- Node.js and required tools for CrewAI (see CrewAI documentation)
- Ollama installed locally

## Ollama

### Local installation

- On Windows (with Scoop)
```powershell
scoop install ollama
```

- On macOS (with Homebrew)
```bash
brew install ollama
```

- On Linux
Refer to Ollama's official documentation for distribution-specific instructions: https://ollama.com/

### Install a model and run it

1. Pull a model (example):
```bash
ollama pull llama3.2
```

2. Start the Ollama service:
```bash
ollama serve
```

Tip: Ensure the port used by Ollama is free and the service is running before calling its API from CrewAI.

### Sources
- Ollama documentation: https://ollama.com/

## CrewAI

### Installation
Follow the official CrewAI documentation:
https://docs.crewai.com/en/installation

### Example commands for this project
```bash
crewai create flow crewai_flow_with_ollama
uv add ollama
crewai install
crewai run
```

### Quick troubleshooting
- If "ollama serve" does not start: check logs and permissions, and try restarting the machine if needed.
- If CrewAI cannot reach Ollama: verify the Ollama service is running and accessible from the local machine.

## License and credits
- This repository is an example integration. Check the licenses of the used tools (CrewAI, Ollama, models) for usage and redistribution terms.

<!-- End of file -->



