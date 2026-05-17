import ollama

def analyze_image(image_path):

    response = ollama.chat(
        model='qwen2.5vl:3b',
        messages=[
            {
                'role': 'user',
                'content': 'Explain this image or flowchart in detail',
                'images': [image_path]
            }
        ]
    )

    return response['message']['content']