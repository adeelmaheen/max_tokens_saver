# max_tokens_saver

max_tokens_saver is a Python utility for tracking and saving the number of tokens used in your OpenAI API requests. This helps you monitor usage, optimize costs, and debug token-related issues in your applications.

## Features

- Track token usage for each API call
- Save token counts to a file or database
- Simple integration with existing OpenAI workflows
- Customizable logging and reporting

## Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/yourusername/max_tokens_saver.git
cd max_tokens_saver
pip install -r requirements.txt
```

## Usage

Import the main module and use it to track your OpenAI API calls:

```python
from max_tokens_saver import TokenSaver

token_saver = TokenSaver(log_file="tokens.log")

response = openai.ChatCompletion.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Hello!"}]
)

token_saver.save_tokens(response)
```

## Configuration

You can customize the log file location and reporting format in the `TokenSaver` initialization.

## Example

See the `examples/` directory for sample scripts demonstrating integration.

## Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

## License

This project is licensed under the MIT License.

## Contact

For questions or support, please open an issue on GitHub.
