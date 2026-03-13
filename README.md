# DeepDive

**Multi-Agent Research Synthesis Engine**

Three specialized AI agents collaborate to transform any topic into a comprehensive, structured research report.

```
┌──────────────────────────────────────────────────────────┐
│                   DEEPDIVE PIPELINE                      │
│                                                          │
│   ┌──────────────┐                                      │
│   │  DECOMPOSER  │  "What are the key angles?"          │
│   │    Agent      │──────┐                               │
│   └──────────────┘      │                               │
│                          ▼                               │
│              ┌─── Sub-question 1                        │
│              │                                           │
│   ┌──────────┤── Sub-question 2    ┌──────────────┐    │
│   │RESEARCHER│                      │ SYNTHESIZER  │    │
│   │  Agent   ├── Sub-question 3 ──►│    Agent      │    │
│   │          │                      │              │    │
│   └──────────┤── Sub-question N    └──────┬───────┘    │
│              │                             │             │
│              └─── ...                      ▼             │
│                                    ┌──────────────┐     │
│                                    │   Research    │     │
│                                    │   Report.md   │     │
│                                    └──────────────┘     │
└──────────────────────────────────────────────────────────┘
```

## How It Works

1. **Decomposer Agent** analyzes the topic and breaks it into 3-5 focused, researchable sub-questions
2. **Researcher Agent** independently investigates each sub-question with structured analysis
3. **Synthesizer Agent** weaves all findings into a cohesive report with executive summary, key takeaways, and further research directions

The pipeline produces a publication-ready markdown report saved to the `output/` directory.

## Quick Start

```bash
# Clone and install
git clone https://github.com/yourusername/deepdive.git
cd deepdive
pip install -r requirements.txt

# Configure your API key
cp .env.example .env
# Edit .env with your API key

# Run
python main.py "The future of quantum computing in cryptography"
```

## Configuration

Set your provider in `.env`:

| Variable | Description |
|----------|-------------|
| `LLM_PROVIDER` | `anthropic` or `openai` |
| `ANTHROPIC_API_KEY` | Your Anthropic API key |
| `OPENAI_API_KEY` | Your OpenAI API key |
| `ANTHROPIC_MODEL` | Model to use (default: `claude-sonnet-4-20250514`) |
| `OPENAI_MODEL` | Model to use (default: `gpt-4o`) |

## Example Output

```
Phase 1: Decomposing topic into sub-questions...
  1. What is the current state of quantum computing hardware?
  2. How does quantum computing threaten existing cryptographic systems?
  3. What post-quantum cryptography standards are emerging?
  4. What is the realistic timeline for cryptographically relevant quantum computers?

Phase 2: Investigating sub-questions...
  ✓ What is the current state of quantum computing hardware?
  ✓ How does quantum computing threaten existing cryptographic systems?
  ✓ What post-quantum cryptography standards are emerging?
  ✓ What is the realistic timeline for cryptographically relevant quantum computers?

Phase 3: Synthesizing findings into report...

Report saved to output/the_future_of_quantum_computing_in_cr_20260313_142355.md
```

## Project Structure

```
deepdive/
├── main.py                   # CLI entry point
├── llm.py                    # Unified LLM interface (Anthropic/OpenAI)
├── agents/
│   ├── decomposer.py         # Topic decomposition agent
│   ├── researcher.py         # Sub-question investigation agent
│   └── synthesizer.py        # Report synthesis agent
├── pipeline/
│   └── orchestrator.py       # Pipeline controller
├── output/                   # Generated reports
├── requirements.txt
└── .env.example
```

## Tech Stack

- **Python 3.12+**
- **Anthropic SDK / OpenAI SDK** — dual-provider support
- **Rich** — terminal UI with progress indicators

## License

MIT
