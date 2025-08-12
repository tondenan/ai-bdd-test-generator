# AI-powered BDD Test Case Generator

This open-source tool generates **BDD Gherkin test cases** automatically from user stories and acceptance criteria, using Generative AI (OpenAI API).

## Features
- Converts plain text requirements into Gherkin scenarios
- Supports **positive, negative, and boundary** test cases
- Customizable prompts for different test styles
- CLI tool for local or CI/CD use

## Installation
```bash
git clone https://github.com/yourusername/ai_bdd_test_generator.git
cd ai_bdd_test_generator
pip install -r requirements.txt
```

## Usage
```bash
python src/main.py --story "As a user, I want to log in with email and password..." --criteria "1. Valid credentials log in successfully. 2. Invalid credentials show error."
```

## Example Output
```gherkin
Feature: User Login

Scenario: Successful login
  Given I am on the login page
  When I enter a valid email and password
  Then I should be redirected to the dashboard

Scenario: Invalid password
  Given I am on the login page
  When I enter a valid email and an invalid password
  Then I should see an error message "Invalid credentials"
```

## Contributing
Pull requests are welcome! Please open an issue to discuss your idea before contributing.

## License
MIT License


## Playwright Integration
This project now supports **automatic mapping of generated Gherkin steps to Playwright test automation**.

### Running Playwright Tests
1. Install Playwright browsers:
```bash
playwright install
```
2. Run Behave with Playwright steps:
```bash
behave
```

Step definitions are in `src/steps.py` and correspond to the generated Gherkin scenarios.

---

## Playwright + Cucumber Integration (TypeScript)

This repo includes a ready-to-run **Playwright + Cucumber** scaffold to execute the AI-generated `.feature` files.

### 1) Generate Gherkin from your story
```bash
# From repo root (Python)
python src/main.py   --story "As a user, I want to reset my password..."   --criteria "1) Send link if email exists; 2) Link expires in 1 hour; 3) Strong password rules"   --api_key $OPENAI_API_KEY   --save_feature playwright-cucumber/features/generated.feature
```

### 2) Install Node test runner deps
```bash
cd playwright-cucumber
npm install
npx playwright install
```

### 3) Run Cucumber tests with Playwright
```bash
npm test
```

- Your generated scenarios live at: `playwright-cucumber/features/generated.feature`
- Generic step definitions are in: `playwright-cucumber/features/step_definitions/steps.ts`
- Add richer steps and page objects under `pages/` as needed.
