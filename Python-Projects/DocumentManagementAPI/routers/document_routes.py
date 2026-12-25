import os
import shutil
from fastapi import APIRouter, HTTPException, UploadFile, File
from services.document_services import (
    get_all_documents,
    get_document_by_id,
    generate_document_id,
    create_document,
    update_document,
    delete_document
)

router = APIRouter()


@router.get("/documents")
def get_documents():
    documents = get_all_documents()
    return documents

@router.get("/documents/search")
def search_documents(search: str = None, category: str = None):

    documents = get_all_documents()

    if search:
        documents = [
            document for document in documents
            if search.lower() in document["title"].lower()
        ]

    if category:
        documents = [
            document for document in documents
            if category.lower() == document["category"].lower()
        ]

    return documents

@router.get("/documents/{document_id}")
def get_document(document_id: int):
    document = get_document_by_id(document_id)

    if document is None:
        raise HTTPException(status_code=404, detail="Document not found")

    return document


# @router.post("/documents")
# def post_document(document: dict):
#     documents = create_document(document)
#     return documents


@router.put("/documents/{document_id}")
def put_document(document_id: int, updated_data: dict):
    document = update_document(document_id, updated_data)

    if document is None:
        raise HTTPException(status_code=404, detail="Document not found")

    return document


@router.delete("/documents/{document_id}")
def remove_document(document_id: int):
    document = delete_document(document_id)

    if document is None:
        raise HTTPException(status_code=404, detail="Document not found")

    return document


# Upload file and automatically save its details in JSON
@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):

    # 1. Create upload folder
    upload_folder = "documents"
    os.makedirs(upload_folder, exist_ok=True)

    # 2. Get safe filename
    filename = os.path.basename(file.filename)

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename"
        )

    # 3. Generate unique document ID
    new_id = generate_document_id()

    # 4. Save actual uploaded file
    file_path = os.path.join(upload_folder, filename)

    if os.path.exists(file_path):
        raise HTTPException(
            status_code=409,
            detail="A file with this name already exists"
        )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 5. Create document metadata
    document_data = {
        "id": new_id,
        "title": os.path.splitext(filename)[0],
        "filename": filename,
        "category": "Uncategorized",
        "description": "Uploaded document"
    }

    # 6. Save metadata in documents.json
    create_document(document_data)

    return {
        "message": "File uploaded successfully",
        "document": document_data,
        "file_path": file_path
    }