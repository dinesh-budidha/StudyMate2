from services.llm_service import LLMService

class ReportGenerator:
    """Generate various types of reports and summaries"""
    
    def __init__(self, llm_service: LLMService):
        self.llm_service = llm_service
    
    def generate_report(self, content: str, report_type: str) -> str:
        """Generate report based on type"""
        return self.llm_service.summarize_text(content, report_type)