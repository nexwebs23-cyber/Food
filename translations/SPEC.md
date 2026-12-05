# Zaika Worlds — recipe translation spec

Goal: translate one recipe's English text into the 12 non-English site
languages so its pages become indexable in every language.

Source: `translations/src/<recipe-id>.json` (English: name, desc, alt,
cat, servings, diff_en, extra_en with keys intro/ing/steps/faq/notes/
mistakes/variations/serving/storage/tip — some recipes lack `serving`).

Output: ONE file `translations/recipes/<recipe-id>.json`:

```json
{
  "id": "<recipe-id>",
  "extra":     {"hi": {…}, "ru": {…}},
  "extra_new": {"es": {…}, "fr": {…}, "ar": {…}, "pt": {…}, "rus": {…},
                "zh": {…}, "ja": {…}, "de": {…}, "tr": {…}, "bn": {…}},
  "lang_new":  {"es": [name, desc, alt], "fr": […], "ar": […], "pt": […],
                "rus": […], "zh": […], "ja": […], "de": […], "tr": […],
                "bn": […]},
  "lang_data": {"hi": {…}, "ru": {…}}
}
```

## Long-form object (extra.hi, extra.ru, extra_new.<lang>)

Translate EVERY key present in `extra_en` EXCEPT `alt` and `desc`.
Keys: intro (str), ing (list of str), steps (list of str),
faq (list of [question, answer] pairs), notes (list), mistakes (list),
variations (list), serving (str, only if present in English),
storage (str), tip (str).
Keep list lengths and order EXACTLY as the English. Translate the full
text of every item — no summaries, no omissions.

## Short-form

- `lang_new.<lang>` = [translated name, translated desc, translated alt]
  for the 10 extra_new languages. Name: keep the dish name recognisable
  (transliterate proper dish names, e.g. "Dal Makhani" stays; translate
  descriptive parts like "Restaurant-Style").
- `lang_data.hi` / `lang_data.ru` = {name, catLabel, diff, servings,
  desc, intro, ing, steps, tip, alt}:
  - name/desc/alt: same translations as above.
  - intro/ing/steps/tip: reuse the long-form translation (same text).
  - catLabel: from the table below by the recipe's `cat`.
  - diff: Easy → hi आसान / ru Aasan; Medium → hi मध्यम / ru Darmiyana;
    Hard → hi कठिन / ru Mushkil.
  - servings: translate the English servings string, e.g.
    "5 people" → hi "5 लोगों के लिए", ru "5 log"; "24 cookies" →
    hi "24 कुकीज़", ru "24 cookies"; "4 log" → hi "4 लोगों के लिए",
    ru "4 log". Keep the number, translate the unit word naturally.

## catLabel table (by `cat`)

| cat | hi | ru |
|---|---|---|
| world | वर्ल्ड फूड | World Food |
| meetha | मीठा | Meetha |
| drinks | पेय पदार्थ | Drinks |
| desi | देसी खाना | Desi Khane |
| bbq | बारबेक्यू | BBQ |
| nashta | नाश्ता | Nashta |
| street | स्ट्रीट फ़ूड | Street Food |
| asian | एशियाई खाना | Asian Khane |
| rice | चावल के व्यंजन | Chawal Ke Khane |
| fish | मछली के व्यंजन | Machhli Ke Khane |
| grill | ग्रिल और बारबेक्यू | Grill Aur BBQ |
| middle-eastern | Middle Eastern Dishes | Middle Eastern Dishes |
| street-food | Street Food | Street Food |
| desi-dishes | देसी व्यंजन | Desi Dishes |
| breakfast | नाश्ता | Breakfast |
| desserts | मिठाई | Desserts |

If a `cat` is not in the table, translate the English catLabel naturally.

## Rules (all languages)

- Scripts: hi = Devanagari; ru = Roman Urdu (Latin letters, Urdu words
  spelled the common Roman way, e.g. "chawal ko dho kar"); ar = Arabic;
  rus = Cyrillic; zh = Simplified Chinese; ja = Japanese; bn = Bengali;
  es/fr/pt/de/tr = Latin with correct accents.
- NUMBERS: keep every number EXACTLY as in English, Western digits
  (750g, 1/2 tsp, 30 minutes → "30" + translated unit word). Never
  convert units, never change quantities or times.
- Units: translate unit words (cup, tbsp, tsp, minutes, hours) into the
  target language's normal cooking usage; keep "g/kg/ml/°C" as-is.
- Natural cooking language, same tone as the English (warm, simple).
  No em dashes. No added facts, no removed facts.
- Dish/ingredient proper names (biryani, garam masala, kasuri methi,
  rajma…) stay transliterated, not translated into something else.
- JSON must be valid UTF-8. Escape nothing unnecessarily.
