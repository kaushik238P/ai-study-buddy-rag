def analyze_page(page):

    text = page.get_text().strip()

    images = page.get_images(full=True)

    return {
        "text_length": len(text),
        "image_count": len(images)
    }
    
def route_page(page):

    info = analyze_page(page)

    text_length = info["text_length"]
    image_count = info["image_count"]

    if text_length == 0 and image_count > 0:
        return "ocr"

    if text_length > 0 and image_count > 0:
        return "mixed"

    if text_length > 0:
        return "text"

    return "unknown"
 

def route_document(document):

    routes = []

    for page_num, page in enumerate(document):

        routes.append({
            "page": page_num + 1,
            "route": route_page(page)
        })

    return routes

def route_summary(routes):

    summary = {}

    for route in routes:

        route_type = route["route"]

        summary[route_type] = (
            summary.get(route_type, 0) + 1
        )

    return summary