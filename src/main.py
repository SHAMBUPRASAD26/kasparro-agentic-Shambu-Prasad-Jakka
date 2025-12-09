from src.orchestrator import Orchestrator


def main():
    orchestrator = Orchestrator()
    orchestrator.run()
    print("All pages generated in the 'output' folder.")


if __name__ == "__main__":
    main()
