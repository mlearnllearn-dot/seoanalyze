import textstat

def basic_seo_analysis(content: str):
    return {
        "word_count": len(content.split()),
        "readability_score": textstat.flesch_reading_ease(content),
        "grade_level": textstat.text_standard(content),
    }
