import requests
import json
import os

# URL de tu API local
API_URL = "http://localhost:5000"

def test_health():
    """Probar el health check"""
    print(" Testing health endpoint...")
    try:
        response = requests.get(f"{API_URL}/health")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except requests.exceptions.ConnectionError:
        print(" Connection failed! Make sure your API is running with: python app.py")
    except Exception as e:
        print(f" Error: {str(e)}")
    print("-" * 50)

def test_info():
    """Probar endpoint de información"""
    print(" Testing info endpoint...")
    try:
        response = requests.get(f"{API_URL}/")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except requests.exceptions.ConnectionError:
        print(" Connection failed! Make sure your API is running with: python app.py")
    except Exception as e:
        print(f" Error: {str(e)}")
    print("-" * 50)

def find_test_files():
    """Buscar archivos de prueba en la carpeta actual"""
    supported_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.pdf']
    current_files = os.listdir('.')
    
    test_files = []
    for file in current_files:
        if any(file.lower().endswith(ext) for ext in supported_extensions):
            test_files.append(file)
    
    return test_files

def test_ocr(image_path):
    """Probar OCR con una imagen"""
    print(f" Testing OCR with: {image_path}")
    
    try:
        with open(image_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(f"{API_URL}/extract-text", files=files)
        
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f" Success: {result['success']}")
            print(f" Filename: {result['filename']}")
            print(f" Confidence: {result['confidence']}")
            print(f" Characters: {result['character_count']}")
            print(f" Processing time: {result['processing_time']}")
            print(f" Neural engine: {result['neural_engine']}")
            print(f" Text preview: {result['extracted_text'][:300]}...")
        else:
            print(f" Error: {response.json()}")
            
    except FileNotFoundError:
        print(f" File not found: {image_path}")
        print(" Put an image file in the same folder and update the path")
    except requests.exceptions.ConnectionError:
        print(" Connection failed! Make sure your API is running with: python app.py")
    except Exception as e:
        print(f" Error: {str(e)}")
    
    print("-" * 50)

def test_with_invalid_file():
    """Probar con un archivo inválido"""
    print(" Testing with invalid file...")
    
    # Crear un archivo de texto temporal
    with open("temp_test.txt", "w") as f:
        f.write("This is a test text file")
    
    try:
        with open("temp_test.txt", 'rb') as f:
            files = {'file': f}
            response = requests.post(f"{API_URL}/extract-text", files=files)
        
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        
    except Exception as e:
        print(f" Error: {str(e)}")
    finally:
        # Eliminar archivo temporal
        if os.path.exists("temp_test.txt"):
            os.remove("temp_test.txt")
    
    print("-" * 50)

if __name__ == "__main__":
    print("AURA NEURAL ENGINE - API CLIENT TEST")
    print("=" * 50)
    
    # Probar endpoints básicos
    test_health()
    test_info()
    
    # Buscar archivos de prueba
    test_files = find_test_files()
    
    if test_files:
        print(f" Found {len(test_files)} test file(s): {', '.join(test_files)}")
        print("-" * 50)
        
        # Probar OCR con el primer archivo encontrado
        test_ocr(test_files[0])
        
        # Si hay más archivos, preguntar si quiere probarlos
        if len(test_files) > 1:
            print(f" Found more files: {', '.join(test_files[1:])}")
            print("   You can test them by calling: test_ocr('filename.jpg')")
            print("-" * 50)
    else:
        print(" No test files found in current directory")
        print(" Add an image (.jpg, .png, etc.) or PDF file to test OCR")
        print("   Supported formats: JPG, PNG, GIF, BMP, TIFF, PDF")
        print("-" * 50)
    
    # Probar con archivo inválido
    test_with_invalid_file()
    
    print("Testing completed!")
    print("\n Next steps:")
    print("   1. Make sure your API is running: python app.py")
    print("   2. Add some images or PDFs to test OCR")
    print("   3. Open demo.html in your browser for visual testing")