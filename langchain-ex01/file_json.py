"""Load food data from JSON and return only vegetables using LangChain."""

from pathlib import Path

from langchain_community.document_loaders import JSONLoader


def load_veggies(file_path: str) -> list:
    """Use JSONLoader with a jq filter to select only vegetables."""
    loader = JSONLoader(
        file_path=file_path,
        jq_schema='.foods[] | select(.category == "vegetable")',
        text_content=False,
    )
    return loader.load()


def main():
    path = Path(__file__).parent / "data.json"
    docs = load_veggies(str(path))

    print(f"Found {len(docs)} vegetables:\n")
    for doc in docs:
        print(f"  - {doc.page_content}")


if __name__ == "__main__":
    main()
