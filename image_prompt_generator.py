def generate_image_prompts(task_name, samples):
    prompts = []

    for i in range(samples):
        prompt = f"High quality synthetic image for {task_name} dataset sample {i+1}"
        prompts.append(prompt)

    return prompts