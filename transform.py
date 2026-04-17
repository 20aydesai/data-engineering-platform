def transform_data(data):
    return [{"title": d["title"].upper(), "body": d["body"]} for d in data]
