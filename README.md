# Groq-Powered Dietary Recipe Optimizer

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)  
![Groq](https://img.shields.io/badge/Powered%20by-Groq-00D26A?logo=groq&logoColor=white)  
![License](https://img.shields.io/badge/License-MIT-green)

An ultra-fast, multi-agent AI system that generates delicious dinner recipes tailored to **strict dietary constraints** — high-protein, low-carb, gluten/dairy/nut-free, diabetes-safe — using **Groq’s lightning-fast inference**.

Built with a creative **RecipeCreatorAgent** and a ruthless **NutritionEvaluatorAgent** that iterates until every single rule is satisfied.

## Features

- Dual-agent loop (creative → strict refinement)
- Usually converges in 2–4 attempts
- < 1 second per generation with Groq
- Easily customizable constraints & model
- Works perfectly with the latest `llama-3.3-70b-versatile`

## Quick Start

```bash
git clone https://github.com/joan1011/EVALUATOR-OPTIMIZER.git
cd EVALUATOR-OPTIMIZER
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
# .venv\Scripts\activate    # Windows
pip install groq python-dotenv