
import json


# Get all documents
def get_all_documents():
    with open("data/documents.json", "r") as file:
        data = json.load(file)
        return data


# Search document by ID
def get_document_by_id(document_id):
    documents = get_all_documents()

    for document in documents:
        if document["id"] == document_id:
            return document

    return None


# Generate a new unique document ID
def generate_document_id():
    documents = get_all_documents()

    if not documents:
        return 101

    new_id = max(document["id"] for document in documents) + 1

    return new_id


# Create a new document
def create_document(document):
    documents = get_all_documents()

    # Check for duplicate ID
    if any(existing["id"] == document["id"] for existing in documents):
        raise ValueError("Document ID already exists")

    documents.append(document)

    with open("data/documents.json", "w") as file:
        json.dump(documents, file, indent=4)

    return document


# Update existing document
def update_document(document_id, updated_data):
    documents = get_all_documents()

    for document in documents:
        if document["id"] == document_id:
            document.update(updated_data)

            with open("data/documents.json", "w") as file:
                json.dump(documents, file, indent=4)

            return document

    return None


# Delete existing document
def delete_document(document_id):
    documents = get_all_documents()

    for document in documents:
        if document["id"] == document_id:
            documents.remove(document)

            with open("data/documents.json", "w") as file:
                json.dump(documents, file, indent=4)

            return document

    return None
