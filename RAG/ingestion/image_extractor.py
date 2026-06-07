import os


def extract_images(
    document,
    output_folder="extracted_images"
):

    os.makedirs(
        output_folder,
        exist_ok=True
    )

    extracted_images = []

    for page_num, page in enumerate(document):

        images = page.get_images(
            full=True
        )

        for image_index, image in enumerate(images):

            try:

                xref = image[0]

                base_image = document.extract_image(
                    xref
                )

                width = base_image.get(
                    "width",
                    0
                )

                height = base_image.get(
                    "height",
                    0
                )

                image_bytes = base_image[
                    "image"
                ]

                image_ext = base_image[
                    "ext"
                ]

                # -------------------------
                # FILTER 1
                # Tiny dimensions
                # -------------------------

                if width < 250 or height < 250:
                    continue

                # -------------------------
                # FILTER 2
                # Tiny area
                # -------------------------

                area = width * height

                if area < 100000:
                    continue

                # -------------------------
                # FILTER 3
                # Tiny file size
                # -------------------------

                file_size_kb = (
                    len(image_bytes) / 1024
                )

                if file_size_kb < 10:
                    continue

                image_name = (
                    f"page_{page_num + 1}"
                    f"_img_{image_index + 1}"
                    f".{image_ext}"
                )

                image_path = os.path.join(
                    output_folder,
                    image_name
                )

                with open(
                    image_path,
                    "wb"
                ) as file:

                    file.write(
                        image_bytes
                    )

                extracted_images.append(
                    {
                        "page": page_num + 1,
                        "image_path": image_path,
                        "extension": image_ext,
                        "width": width,
                        "height": height
                    }
                )

            except Exception as error:

                print(
                    f"Image extraction failed "
                    f"on page {page_num + 1}: "
                    f"{error}"
                )

    print(
        f"Images Extracted: "
        f"{len(extracted_images)}"
    )

    return extracted_images