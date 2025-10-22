# Cloud Native Test Utils

This repository provides utilities for testing cloud-native applications, including API validation and Lambda invocation helpers.

## Project Structure

- `src/` - Source code for utilities
  - `api_validator.py` - API validation logic
  - `lambda_invoker.py` - Lambda invocation helper
- `tests/` - Unit tests for the utilities
  - `test_api_validator.py`
  - `test_lambda_invoker.py`
- `infra/` - Infrastructure configuration
  - `task-def.json` - Example task definition
- `requirements.txt` - Python dependencies
- `pytest.ini` - Pytest configuration
- `Dockerfile` - Container setup

## Getting Started

1. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```
2. **Run tests:**
   ```sh
   pytest
   ```
3. **Build Docker image:**
   ```sh
   docker build -t cloud-native-test-utils .
   ```

## Usage

Import and use the utilities in your own test scripts or CI/CD pipelines.

## License

MIT License
