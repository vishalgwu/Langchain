# LangChain Playground

Small, focused scripts for learning LangChain one concept at a time.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white) ![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square) ![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=white)

| Folder | Topic |
|---|---|
| `LLMs/`, `chatModels/` | OpenAI, Claude, Google and Hugging Face models |
| `EmbeddedModels/` | Hosted and local embeddings |
| `chains/`, `Runnable/` | Sequential, parallel and conditional composition |
| `output_parsers/`, `structured_output/` | String, JSON and Pydantic output |
| `Rags/` | Document loaders, text splitters, agents and a YouTube transcript chatbot |
| `Stremelit/` | Streamlit chat and prompt interfaces |

## Run

```bash
pip install -r req.txt
cp .env.example .env     # add your own API keys
python chains/seq_chain.py
```

Learning code, not a packaged library. Keys are never stored in the repository.

---

By [Vishal Fulsundar](https://github.com/vishalgwu) · [Portfolio](https://vishalgwu.github.io/vishal-portfolio/) · [LinkedIn](https://www.linkedin.com/in/vishalfulsundar/)
