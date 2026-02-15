
import re
import string


def count_specific_word(text, search_word):

    if not text:
        return 0
    
    # Cleaning punctuation
    clean_text = text.lower().translate(str.maketrans('', '', string.punctuation))
    words = clean_text.split()
    
    count = 0
    i = 0
    #Using a while loop 
    while i < len(words):
        if words[i] == search_word.lower():
            count += 1
        i += 1
    return count

def identify_most_common_word(text):
    if not text.strip():
        return None
        
    clean_text = text.lower().translate(str.maketrans('', '', string.punctuation))
    words = clean_text.split()
    
    if not words:
        return None
    
    counts = {}
    #Using a for loop 
    for w in words:
        counts[w] = counts.get(w, 0) + 1
        
    most_common = None
    max_val = 0
    for word, num in counts.items():
        if num > max_val:
            max_val = num
            most_common = word
            
    return most_common

def calculate_average_word_length(text):
    
    if not text.strip():
        return 0.0
        
    clean_text = text.translate(str.maketrans('', '', string.punctuation))
    words = clean_text.split()
    
    if not words:
        return 0.0
    
    total_chars = 0
    for w in words:
        total_chars += len(w)
        
    return float(total_chars / len(words))

def count_paragraphs(text):
    
    if not text.strip():
        return 1
        
    parts = text.split('\n\n')
    paras = []
    for p in parts:
        if p.strip():
            paras.append(p)
            
    return len(paras) if len(paras) > 0 else 1

def count_sentences(text):

    if not text.strip():
        return 1
        
    sentences = [s for s in re.split(r'[.!?]', text) if s.strip()]
    
    return len(sentences) if len(sentences) > 0 else 1

# Program Execution 
if __name__ == "__main__":
    file_name = 'news_article.txt'
    
    try:
        
        with open(file_name, 'r') as f:
            article_content = f.read()

        # The specified search word 
        target = "machine"

        # Displaying all results 
        print("--- News Article Analysis Results ---")
        print(f"Count of '{target}': {count_specific_word(article_content, target)}")
        print(f"Most Common Word: {identify_most_common_word(article_content)}")
        print(f"Average Word Length: {calculate_average_word_length(article_content):.2f}")
        print(f"Number of Paragraphs: {count_paragraphs(article_content)}")
        print(f"Number of Sentences: {count_sentences(article_content)}")

    except FileNotFoundError:

        print(f"Error: {file_name} not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
        