import sys


class RecommenderException(Exception):
    def __init__(self, error: Exception):
        _, _, tb = sys.exc_info()
        file_name = tb.tb_frame.f_code.co_filename if tb else "unknown"
        line_no = tb.tb_lineno if tb else "?"
        message = f"Error in [{file_name}] at line [{line_no}]: {error}"
        super().__init__(message)