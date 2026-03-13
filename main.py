from google.cloud import vision

def main():
    # Creates a client
    client = vision.ImageAnnotatorClient()

    file_name = 'test02.png'

    with open(file_name, 'rb') as image_file:
        content = image_file.read()

    image = vision.Image(content=content)

    request = vision.AnnotateImageRequest(
        image=image,
        features=[vision.Feature(type_=vision.Feature.Type.TEXT_DETECTION)],
        image_context=vision.ImageContext(
            language_hints=['ko']  # 한국어 우선 인식
        )
    )

    response = client.annotate_image(request)
    detections = response.text_annotations

    print('Text:')
    for text in detections:
        print(text)

    if response.error.message:
        raise Exception(f'Google Vision API Error: {response.error.message}')

if __name__ == '__main__':
    main()
