# DishWise AI v1.0.2
Know what to order. / Descubre qué merece la pena pedir.

Portable agent skill for restaurant discovery, review-backed dish ranking, menu photos, budget, nutrition and drinks. No paid API required for the initial version; web and image capabilities depend on the host. FoodTrace integration is conditional, not implemented as a connector.

## Usage
In a host supporting agent skills, import the skill ZIP if supported. Otherwise upload SKILL.md and references and ask the assistant to follow them. Enable web search if available. Example: «Estoy en [restaurante, ciudad]. Analiza las reseñas y dime qué pedir por menos de 30 €». Share a menu photo for current prices.

## Google Maps mobile links
Open a restaurant in Google Maps, tap Share, copy the link and paste it into an activated DishWise AI chat. A standalone link triggers restaurant identification and dish recommendations. Supports full and shortened Maps links when the host can resolve them. If blocked, provide the name and city or a screenshot.

## Tests
`python -m unittest discover -s evaluations -p 'test_*.py'`
`python scripts/rank_dishes.py < examples/reviews.json`
Manual scenarios are in evaluations/scenarios.md. No live restaurant evaluation has been completed.

## Limitations
Public review access is incomplete; no scraping, API credentials, GPS integration or live FoodTrace connector included. Nutritional and allergen guidance is not a guarantee. Ranking scores are heuristics. Name availability and trademark status have not been verified.

## v1.0.2
Fail-closed Maps identity gate: blocked or ambiguous URLs never fall back to previous restaurants or memory. Ask for name/city or screenshot instead. Regression scenarios added; live validation pending.
