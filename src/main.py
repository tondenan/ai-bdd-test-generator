import argparse
import openai

def generate_bdd_scenarios(story, criteria, api_key):
    openai.api_key = api_key
    prompt = f"You are a senior QA automation engineer. Generate 5 Gherkin test cases for the following user story and acceptance criteria. Include positive, negative, and boundary cases.\n\nUser Story: {story}\n\nAcceptance Criteria: {criteria}"
    
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        temperature=0.5,
        max_tokens=500
    )
    
    return response.choices[0].text.strip()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI-powered BDD Test Case Generator")
    parser.add_argument("--story", required=True, help="User story text")
    parser.add_argument("--criteria", required=True, help="Acceptance criteria text")
    parser.add_argument("--api_key", required=True, help="OpenAI API Key")
    parser.add_argument("--save_feature", help="Path to save generated Gherkin (e.g., features/generated.feature)")
    args = parser.parse_args()

    output = generate_bdd_scenarios(args.story, args.criteria, args.api_key)
    if args.save_feature:
        os.makedirs(os.path.dirname(args.save_feature), exist_ok=True)
        with open(args.save_feature, "w", encoding="utf-8") as g:
            # Ensure it begins with 'Feature:' for Cucumber
            text = output if output.strip().lower().startswith("feature:") else "Feature: Generated Scenarios

" + output
            g.write(text.strip() + "
")
        print(f"Saved Gherkin to {args.save_feature}")
    else:
        print(output)
