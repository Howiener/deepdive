"""DeepDive — Multi-Agent Research Synthesis Engine.

Three AI agents collaborate to produce comprehensive research reports:
Decomposer breaks the topic down, Researcher investigates each angle,
and Synthesizer weaves it all into a cohesive report.
"""

import argparse
import sys

from pipeline.orchestrator import run


def main() -> None:
    parser = argparse.ArgumentParser(
        description="DeepDive: AI-powered research synthesis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Example:\n  python main.py \"The future of quantum computing in cryptography\"",
    )
    parser.add_argument("topic", help="Research topic to investigate")

    args = parser.parse_args()

    try:
        run(args.topic)
    except KeyboardInterrupt:
        print("\nAborted.")
        sys.exit(1)


if __name__ == "__main__":
    main()
