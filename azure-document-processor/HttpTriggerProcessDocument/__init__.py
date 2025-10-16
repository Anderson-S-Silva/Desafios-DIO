import logging
import azure.functions as func
from azure.ai.formrecognizer import DocumentAnalysisClient
from azure.core.credentials import AzureKeyCredential
import os

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Iniciando análise de documento...")
    
    try:
        endpoint = os.environ["FORM_RECOGNIZER_ENDPOINT"]
        key = os.environ["FORM_RECOGNIZER_KEY"]
        file_url = req.params.get("fileUrl")

        if not file_url:
            return func.HttpResponse("URL do documento não fornecida.", status_code=400)

        client = DocumentAnalysisClient(endpoint=endpoint, credential=AzureKeyCredential(key))
        poller = client.begin_analyze_document_from_url("prebuilt-document", file_url)
        result = poller.result()

        response = [{"field": field.value} for field in result.documents[0].fields.values()] if result.documents else []

        return func.HttpResponse(str(response), mimetype="application/json")

    except Exception as e:
        logging.error(f"Erro ao processar documento: {e}")
        return func.HttpResponse(f"Erro interno: {str(e)}", status_code=500)
