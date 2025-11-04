
def generate_response(message, analysis):
    return f"""
    You asked: {message}
    Here's what I found:
    {analysis['summary']}
    Recommendation: {analysis['recommendation']}
    """
