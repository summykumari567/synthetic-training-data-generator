def generate_text_data(task_name, samples):
    data = []

    for i in range(samples):
        text = f"Sample synthetic text data {i+1} for {task_name}"
        data.append(text)

    return data