import argparse
import sys
import re
from pypdf import PdfReader

def extract_text_from_pdf(pdf_path):
    """
    Extracts text from a standard college timetable PDF.
    """
    try:
        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        print(f"Error reading PDF: {e}")
        sys.exit(1)

def parse_timetable(text):
    """
    Parses the extracted text to count class sessions.
    This is a heuristic parser looking for common patterns like:
    - Subject Codes (e.g., CS101, PHY-102)
    - Session Types (L = Lecture, T = Tutorial, P = Practical)
    """
    print("Analyzing timetable text...")
    
    # 1. Look for patterns like "Subject: <Name>" or simple codes
    # Assuming a format where subject codes might be 2-3 letters followed by numbers
    subject_pattern = re.compile(r'\b[A-Za-z]{2,4}[- ]?\d{3,4}\b')
    subjects_found = subject_pattern.findall(text)
    
    # 2. Look for session indicators if present (L, T, P)
    # Often in timetables these are in specific columns, but here we just count occurrences
    # as a proxy for "total sessions scheduled".
    # This is highly dependent on PDF format.
    
    # A more robust approach for "Class Counts":
    # Count unique subjects and how often they appear in the grid.
    
    class_counts = {}
    
    if subjects_found:
        print(f"Found {len(subjects_found)} potential subject slots.")
        for subject in subjects_found:
            # Normalize subject code
            subj = subject.replace(" ", "").replace("-", "").upper()
            if subj in class_counts:
                class_counts[subj] += 1
            else:
                class_counts[subj] = 1
    else:
        print("No standard subject codes found. Trying to detect generic 'Lecture' slots.")
        # Fallback: Count "Lecture", "Lab", etc.
        lectures = len(re.findall(r'\bLecture\b', text, re.IGNORECASE))
        labs = len(re.findall(r'\bLab\b', text, re.IGNORECASE))
        if lectures > 0:
            class_counts['Generic Lecture'] = lectures
        if labs > 0:
            class_counts['Generic Lab'] = labs

    return class_counts

def main():
    parser = argparse.ArgumentParser(description="Timetable Validator & Class Counter")
    parser.add_argument("pdf_file", help="Path to the timetable PDF file")
    
    if len(sys.argv) < 2:
        parser.print_help()
        sys.exit(1)

    args = parser.parse_args()
    
    print(f"Processing {args.pdf_file}...")
    text = extract_text_from_pdf(args.pdf_file)
    
    if not text.strip():
        print("Error: No text could be extracted from the PDF. It might be an image-based PDF.")
        sys.exit(1)
        
    counts = parse_timetable(text)
    
    print("\n--- Extracted Class Counts (Weekly) ---")
    if counts:
        for subject, count in counts.items():
            print(f"{subject}: {count} sessions")
        print("---------------------------------------")
        print("Note: Verify these counts against your actual schedule.")
    else:
        print("Could not detect specific class counts. Please ensure the PDF has selectable text.")

if __name__ == "__main__":
    main()
