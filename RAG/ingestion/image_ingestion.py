import json

from RAG.ingestion.gemini_parser import describe_image


def process_images(images):

    results = []

    total = len(images)

    for index, image in enumerate(images, start=1):

        print(f"[{index}/{total}] Processing {image['image_path']}")

        try:

            description = describe_image(
                image["image_path"]
            )

            results.append({
                "page": image["page"],
                "image_path": image["image_path"],
                "description": description
            })

        except Exception as e:

            print(f"Error: {e}")

    return results


def save_results(results):

    with open(
        "images_metadata.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )