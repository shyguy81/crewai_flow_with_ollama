# Purpose

This project is a demonstration of crewai bound with ollama.


## Ollama 

### Local installation

``` Windows
scoop install ollama
```

``` Mac
brew install ollama
```

### Install a model and launch it

``` 
ollama pull llama3.2
ollama serve
``` 

### Sources

[For more details](https://ollama.com/)

## CrewAI

### Installation

Follow theses instructions : https://docs.crewai.com/en/installation

### This project

``` 
crewai create flow crewai_flow_with_ollama
uv add ollama
crewai install
crewai run
```



