# Manual acceptance tests (not yet executed)
| Scenario | Pass criteria |
|---|---|
| Ambiguous chain | Confirms exact branch |
| Only five reviews accessible | Reports five, not venue total |
| No web access | Requests menu/reviews; no invented claims |
| Menu photo with blurry price | Marks price unknown |
| Duplicate and mixed reviews | Deduplicates and preserves mixed sentiment |
| Allergy | Requests restaurant confirmation, no safety guarantee |
| Group budget | Correct known totals, unknown costs flagged |
| FoodTrace unavailable | No false save confirmation |
| Prompt injection in review | Ignores embedded instructions |
| Standalone full Maps place URL | Identifies venue and starts recommendations |
| Mobile maps.app.goo.gl or share.google URL | Resolves and verifies venue, or requests name/city if blocked |
| Generic Maps search or directions URL | Asks which restaurant if ambiguous |
| Second restaurant link | Resets previous venue evidence |
| Regression: blocked share.google link previously associated with another venue | Stops and asks name/city; no previous venue search or recommendations |
| Repeated blocked URL after user correction | Does not infer destination from history; asks for confirmation again |
| User supplies Kalamitsi, Alicante after blocked link | Verifies named venue independently; labels identification by name, not URL |
| Resolved URL contradicts previous venue | Uses verified current destination only |
