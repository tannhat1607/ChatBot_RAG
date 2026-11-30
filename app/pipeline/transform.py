import json
from langchain_text_splitters import RecursiveCharacterTextSplitter

def transform_jsonl_to_chunks(input_file: str, output_file: str, chunk_size: int = 1000, chunk_overlap: int = 200):
    """
    Transform JSONL file into chunks of text.

    Args:
        input_file (str): Path to the input JSONL file.
        output_file (str): Path to the output JSONL file where chunks will be saved.
        chunk_size (int): Maximum size of each chunk in characters.
        chunk_overlap (int): Number of overlapping characters between chunks.
    """
    # Initialize the text splitter
    text_splitter = RecursiveCharacterTextSplitter( chunk_size=chunk_size,chunk_overlap=chunk_overlap )

    with open(input_file, "r", encoding="utf-8") as infile, open(output_file, "w", encoding="utf-8") as outfile:
        for line in infile:
            doc = json.loads(line)
            content = doc.get("content", "")
            metadata = doc.get("metadata", {})

            # Split the content into chunks
            chunks = text_splitter.split_text(content)

            for i, chunk in enumerate(chunks):
                if metadata.get("type")=="product_info":
                    enriched_text =
                chunk_doc = {
                    "doc_id": f"{doc['doc_id']}_chunk_{i}",
                    "content": chunk,
                    "metadata": metadata
                }
                outfile.write(json.dumps(chunk_doc, ensure_ascii=False) + "\n")


