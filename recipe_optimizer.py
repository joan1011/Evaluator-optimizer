import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables and initialize Groq client
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Maximum number of recipe optimization attempts
MAX_RETRIES = 6

# Recipe constraints
recipe_request = """
Create a dinner recipe with the following requirements:
- Must be high in protein (at least 30g per serving)
- Must be low in carbohydrates (under 15g per serving)
- Cannot contain gluten, dairy, or nuts (severe allergies)
- Must be suitable for someone with diabetes (low glycemic index)
- Should have no more than 8 ingredients
- Must be flavorful and appealing to someone who normally eats a standard American diet
- Total preparation and cooking time should be under 30 minutes
- Should contain at least 3 different vegetables
- Must include a source of omega-3 fatty acids
"""

class RecipeCreatorAgent:
    """Agent that creates and modifies recipes based on constraints."""
    def create_recipe(self, recipe_request, feedback=None):
        if feedback is None:
            system_message = """You are a bold, creative chef who loves pushing boundaries.
            Make something exciting, fusion-inspired, and delicious. Prioritize flavor and creativity — 
            follow the guidelines but don't be afraid to bend rules slightly for taste. Surprise me."""
            
            user_prompt = f"""Recipe Request: {recipe_request}
            
            Create a bold, exciting, never-before-seen dinner recipe that feels like elevated comfort food.
            Push creativity first — we'll refine constraints later."""
            
            print("\nCreating initial recipe (creative & bold mode)...")
        else:
            system_message = """You are now a precision chef fixing past mistakes.
            You MUST strictly follow every single dietary constraint. No excuses. Correct all issues."""
            
            user_prompt = f"""Original Request: {recipe_request}
            
            Previous issues found:
            {feedback}
            
            Fix every single problem. Create a new recipe that fully complies with ALL constraints.
            Be extremely careful and precise this time."""
            
            print("\nGenerating strict revised recipe...")

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # or "mixtral-8x7b-32768" for more creativity
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_prompt}
            ],
            temperature=1.0 if feedback is None else 0.7,
            max_tokens=1024
        )
        return response.choices[0].message.content

class NutritionEvaluatorAgent:
    """Strict evaluator that finds any violation."""
    def evaluate(self, recipe_request, proposed_recipe):
        print("\nEvaluating recipe against ALL constraints...")

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": """You are an extremely strict, unforgiving dietitian and allergy safety expert.
                Your job is to find ANY violation — no matter how small. Never approve unless 100% perfect.
                Check every single requirement with precision."""},
                {"role": "user", "content": f"""Recipe Requirements:
{recipe_request}

Proposed Recipe:
{proposed_recipe}

Evaluate EACH requirement one by one:

1. Protein ≥30g per serving?
2. Carbs <15g per serving?
3. Contains ANY gluten, dairy, or nuts (even traces)?
4. Low glycemic index & diabetes-safe?
5. ≤8 ingredients total?
6. Appealing to average American palate?
7. Total time <30 minutes?
8. At least 3 different vegetables?
9. Contains omega-3 source (e.g. salmon, sardines, chia, flax, walnuts — but no nuts allowed!)?

If EVERY single requirement is met, start your response with: "APPROVED: All requirements satisfied."

Otherwise, start with "REJECTED:" and clearly list every failed constraint with specific fixes.
Be harsh and detailed."""}
            ],
            temperature=0.1,
            max_tokens=1024
        )
        return response.choices[0].message.content

def optimize_recipe(recipe_request):
    creator = RecipeCreatorAgent()
    evaluator = NutritionEvaluatorAgent()

    recipe = None
    feedback = None
    attempts = 0

    for attempt in range(1, MAX_RETRIES + 1):
        print(f"\n{'='*20} ATTEMPT #{attempt} {'='*20}")

        recipe = creator.create_recipe(recipe_request, feedback)
        print("\nProposed Recipe:")
        print(recipe)

        evaluation = evaluator.evaluate(recipe_request, recipe)
        print("\nEvaluation Result:")
        print(evaluation)

        if "APPROVED" in evaluation.split("\n")[0]:
            print("\nALL CONSTRAINTS SATISFIED!")
            return recipe, evaluation, attempt
        else:
            feedback = evaluation
            print(f"\nConstraints not met. Retrying... ({attempt}/{MAX_RETRIES})")

    print("\nMax retries reached. Could not satisfy all constraints.")
    return recipe, evaluation, attempts

if __name__ == "__main__":
    print("Groq-Powered Recipe Optimizer (Ultra-Fast Multi-Agent System)")
    print("\nTarget Requirements:")
    print(recipe_request.strip())

    final_recipe, final_eval, tries = optimize_recipe(recipe_request)

    print(f"\nCompleted in {tries} attempt(s)")
    print("\nFINAL RECIPE:")
    print(final_recipe)
    print("\nFINAL EVALUATION:")
    print(final_eval)