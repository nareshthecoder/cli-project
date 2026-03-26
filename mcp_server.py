from mcp.server.fastmcp import FastMCP
from pydantic import Field
from mcp.server.fastmcp.prompts import base

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

#  Write a tool to read a doc
@mcp.tool(name="read_doc_content", description="Read the content of a document and return as a string")
def read_doc_content(doc_id: str = Field(description="The id of the document to read")):

  if doc_id not in docs:
    raise ValueError(f"Document {doc_id} not found")
  return docs[doc_id]

#  Write a tool to edit a doc
@mcp.tool(name="edit_doc_content", description="Edit the content of a document replacing a string with new string ")
def edit_doc_content(
    doc_id: str = Field(description="The id of the document to edit"),
    old_string: str = Field(description="The string to replace"), 
    new_string: str = Field(description="The new string to replace the old string with")
    ) :
  if doc_id not in docs:
    raise ValueError(f"Document {doc_id} not found")
  docs[doc_id] = docs[doc_id].replace(old_string, new_string)
  return docs[doc_id]

@mcp.resource("docs://documents",
  name="documents",
  mime_type="application/json")
def list_documents():
  return list(docs.keys())

@mcp.resource("docs://documents/{doc_id}",
  name="document",
  mime_type="text/plain")
def get_document(doc_id: str) -> str:
  if doc_id not in docs:
    raise ValueError(f"Document {doc_id} not found")
  return docs[doc_id]

@mcp.prompt(name="rewrite_doc",
  description="Rewrite a document in markdown format")
def rewrite_doc(doc_id: str):
  return docs[doc_id]


@mcp.prompt(name="format",
    description="Format a document in markdown format")
def format_doc(
    doc_id: str = Field(description="The id of the document to format"),
) -> list[base.Message]:
    prompt = f"""your goal is to reformat a document in markdown format. The document is: {docs[doc_id]}"""
    prompt_messages = [base.Message(role="user", content=prompt)]
    return [base.UserMessage(prompt)]

if __name__ == "__main__":
    mcp.run(transport="stdio")
