# Synthetic Training Data Generator

An AI-powered synthetic data generation tool that creates diverse and labeled datasets for machine learning tasks using Large Language Models (LLMs) and diffusion-model-style prompt generation.

---

## Overview

This project helps developers and AI engineers quickly generate synthetic datasets for training machine learning models. It supports text sample generation, label generation, and image prompt generation for AI workflows.

Synthetic data is useful when:
- Real datasets are unavailable
- Data privacy is important
- Dataset balancing is required
- Large-scale training data is needed

---

## Features

- Generate synthetic text datasets
- Generate labeled training samples
- Generate image generation prompts
- Export dataset files automatically
- Beginner-friendly architecture
- Modular Python code structure

---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| Pandas | Dataset handling |
| NumPy | Data utilities |
| OpenAI Ready | Future AI integration |

---

## Project Structure

```bash
synthetic-training-data-generator/
│
├── app.py
├── requirements.txt
├── README.md
│
├── datasets/
│   ├── generated_text_data.csv
│   └── generated_image_prompts.txt
│
├── generators/
│   ├── text_generator.py
│   ├── image_prompt_generator.py
│   └── label_generator.py
│
└── templates/
    └── prompt_template.txt
```

---

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the application:

```bash
python app.py
```

The application will ask for:
- Machine learning task name
- Number of dataset samples

Generated datasets will be stored inside the `datasets/` folder.

---

## Example Use Cases

- NLP training datasets
- Sentiment analysis datasets
- Computer vision prompt datasets
- AI chatbot training
- Data augmentation workflows

---

## Sample Output

### CSV Dataset

```csv
text,label
Sample synthetic text data 1,positive
Sample synthetic text data 2,negative
```

### Image Prompt

```txt
High quality synthetic image for healthcare dataset sample 1
```

---

## Future Enhancements

- OpenAI API integration
- Stable Diffusion integration
- Multi-class label generation
- Web dashboard
- JSON dataset export
- Hugging Face dataset support

---

## Requirements

```txt
pandas
numpy
openai
```

---

## Author

Summy

GitHub:
https://github.com/summykumari567

---

## License

This project is licensed under the MIT License.