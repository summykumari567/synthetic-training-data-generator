from generators.text_generator import generate_text_data
from generators.image_prompt_generator import generate_image_prompts
from generators.label_generator import generate_labels

def main():
    print("=== Synthetic Training Data Generator ===")

    task_name = input("Enter ML task name: ")
    samples = int(input("Enter number of samples: "))

    text_data = generate_text_data(task_name, samples)
    labels = generate_labels(samples)
    image_prompts = generate_image_prompts(task_name, samples)

    with open("datasets/generated_text_data.csv", "w") as file:
        file.write("text,label\n")
        for text, label in zip(text_data, labels):
            file.write(f"{text},{label}\n")

    with open("datasets/generated_image_prompts.txt", "w") as file:
        for prompt in image_prompts:
            file.write(prompt + "\n")

    print("\nSynthetic dataset generated successfully!")

if __name__ == "__main__":
    main()