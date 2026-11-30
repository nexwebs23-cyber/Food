"""
One-shot script: recreates batch2 recipe data, updates nutrition.json,
recipe_dates.json (article sub-key), and injects everything into index.html.
Run once, then do the fat-index rebuild + push.
"""

import json, re, build_site

# ── Recipe data ───────────────────────────────────────────────────────────────
DATE = "2026-11-30"

ITEMS = [
    {
        "id": "beef-wellington",
        "country": "GB",
        "name": "Traditional Beef Wellington",
        "cat": "world-food",
        "catLabel": "World Food",
        "veg": False,
        "time": 120,
        "diff": "Hard",
        "servings": 4,
        "alt": "Sliced beef wellington on a wooden board showing pink center and golden pastry crust",
        "desc": "Beef tenderloin wrapped in mushroom duxelles and flaky puff pastry, roasted until golden and sliced to reveal a perfect pink centre.",
        "intro": "Beef Wellington is the centrepiece Christmas roast in many British homes. The combination of a tender fillet, earthy mushroom paste, salty prosciutto, and shattering puff pastry is genuinely hard to beat. It looks impressive and it really does taste as good as it looks. The key is drying out the duxelles completely before assembling, and not skipping the chill time in the fridge. Take your time with the steps and it comes together well.",
        "ing": ["800g beef tenderloin fillet, trimmed", "400g chestnut mushrooms, very finely chopped", "6 slices prosciutto crudo", "2 sheets ready-rolled puff pastry", "2 tbsp Dijon mustard", "2 eggs, beaten", "2 shallots, finely diced", "3 garlic cloves, minced", "2 tbsp unsalted butter", "1 tbsp olive oil", "Salt and black pepper"],
        "steps": ["Pat the beef dry with paper towel and season generously with salt and pepper. Heat oil in a large frying pan over high heat and sear the beef on all sides for 2 to 3 minutes until browned. Transfer to a board and brush all over with Dijon mustard while still hot. Leave to cool completely.", "Melt the butter in the same pan over medium heat. Fry the shallots and garlic until soft, about 4 minutes. Add the mushrooms, season well, and cook over high heat for 12 to 15 minutes, stirring regularly, until all moisture has evaporated and the mixture is completely dry. Spread out on a plate to cool.", "Lay a sheet of cling film on the counter. Arrange the prosciutto slices in an overlapping row. Spread the cooled duxelles evenly over the prosciutto. Place the beef at the near edge and roll tightly using the cling film to form a compact log. Twist the ends to seal and refrigerate for at least 30 minutes.", "Unroll the beef onto the puff pastry. Roll up, sealing the edge with beaten egg. Trim excess pastry, fold the ends under neatly, and brush the entire surface with egg wash. Score the top lightly with a knife for decoration. Chill for 15 minutes.", "Preheat the oven to 220C (200C fan). Place the Wellington on a lined baking tray and bake for 25 to 30 minutes until the pastry is deep golden. Rest for 10 minutes before slicing."],
        "tip": "The duxelles must be bone dry or the pastry goes soggy. Cook the mushrooms until no liquid remains and they look almost paste-like. It takes longer than you think.",
        "nutrition": {"calories": 620, "proteinContent": 48, "fatContent": 36, "carbohydrateContent": 24},
        "faq": [
            ["How do I prevent a soggy bottom on Beef Wellington?", "Two steps keep the bottom crisp: cook all moisture out of the mushroom duxelles until completely dry, and wrap the beef tightly in prosciutto before the pastry to create a moisture barrier."],
            ["What cut of beef works best?", "Centre-cut beef tenderloin (chateaubriand) is the standard choice. It has an even thickness which helps it cook uniformly."],
            ["Can I assemble it the day before?", "Yes. Sear the beef, wrap it in prosciutto and duxelles, and chill up to 24 hours ahead. Wrap in pastry up to 6 hours before baking."],
            ["What internal temperature should I aim for?", "Pull it at 52C (125F) for medium-rare. Carryover heat while resting brings it to 55 to 57C."],
            ["Why did my pastry tear in the oven?", "If the pastry is wrapped too tight without chilling, steam can tear it. Chill the wrapped roll for 15 minutes before baking so the butter stays cold."],
            ["What sides go well with Beef Wellington?", "Crispy roasted potatoes, glazed carrots, steamed green beans, and a red wine jus are the classic pairings."],
        ],
        "lang": {
            "ru": {"name": "Говядина Веллингтон", "desc": "Говяжье филе в грибной начинке и слоёном тесте."},
            "hi": {"name": "बीफ वेलिंगटन", "desc": "मशरूम और पफ पेस्ट्री में लिपटा बीफ टेंडरलॉइन।"},
        },
    },
    {
        "id": "swedish-christmas-meatballs",
        "country": "SE",
        "name": "Swedish Christmas Meatballs",
        "cat": "world-food",
        "catLabel": "World Food",
        "veg": False,
        "time": 50,
        "diff": "Easy",
        "servings": 6,
        "alt": "Swedish meatballs in creamy gravy served with lingonberry jam and mashed potatoes",
        "desc": "Tender pork and beef meatballs in a rich cream sauce, served with lingonberry jam and buttery mashed potatoes.",
        "intro": "Swedish meatballs, or kottbullar, are on the Christmas table in virtually every Swedish home. The blend of pork and beef keeps them moist, and the allspice and nutmeg give them that distinctly Scandinavian warmth. The cream gravy is simple but rich, and the lingonberry jam cuts through it perfectly. These are comfort food at their very best and they reheat well the next day, which at Christmas is always useful.",
        "ing": ["500g minced pork", "250g minced beef", "1 small onion, grated", "1 egg", "80ml double cream", "60g breadcrumbs", "1 tsp ground allspice", "1/2 tsp ground nutmeg", "Salt and white pepper", "2 tbsp butter for frying", "400ml beef stock", "150ml double cream for sauce", "1 tbsp plain flour"],
        "steps": ["Mix the breadcrumbs with 80ml cream and leave to soak for 5 minutes. Add the minced pork and beef, grated onion, egg, allspice, nutmeg, salt and white pepper. Mix well with your hands until everything is combined.", "Wet your hands and roll the mixture into small balls about 3cm across. Place them on a plate as you go.", "Melt the butter in a large frying pan over medium heat. Fry the meatballs in batches for 8 to 10 minutes, turning occasionally, until browned all over and cooked through. Set aside.", "Pour off most of the fat, leaving about a tablespoon in the pan. Sprinkle in the flour and stir for 1 minute. Pour in the beef stock gradually, stirring to avoid lumps. Bring to a simmer, then stir in the cream. Season and simmer for 3 to 4 minutes.", "Return the meatballs to the pan, coat in the sauce, and heat through for 2 minutes. Serve with lingonberry jam and mashed potatoes."],
        "tip": "Keeping your hands damp while rolling stops the mixture sticking. Roll all the meatballs before you start frying so they go into the pan at the same size and cook evenly.",
        "nutrition": {"calories": 490, "proteinContent": 34, "fatContent": 32, "carbohydrateContent": 16},
        "faq": [
            ["Can I use all beef instead of pork and beef?", "You can, but all-beef meatballs tend to be firmer. The pork adds fat and keeps them tender. All-beef is fine as a substitution but the texture is slightly different."],
            ["What is lingonberry jam and where do I find it?", "It is a tart Scandinavian berry jam, similar to cranberry sauce but less sweet. IKEA stocks it and many supermarkets carry it in the world foods section."],
            ["Can I make these ahead and freeze them?", "Yes. Freeze the cooked meatballs without the sauce. Thaw overnight and reheat in the sauce when needed."],
            ["How do I keep the meatballs from falling apart?", "The soaked breadcrumbs and egg bind everything together. Make sure the breadcrumbs are fully soaked before mixing and do not overwork the mixture."],
            ["What spices go in Swedish meatballs?", "Allspice and nutmeg are the traditional spices. Some recipes add white pepper and a little ground ginger too."],
            ["Can I cook them in the oven instead of frying?", "Yes, bake at 200C for 15 to 18 minutes, turning once halfway through. You will get less browning but it is easier for large batches."],
        ],
        "lang": {
            "ru": {"name": "Шведские рождественские фрикадельки", "desc": "Нежные фрикадельки в сливочном соусе с брусничным вареньем."},
            "hi": {"name": "स्वीडिश क्रिसमस मीटबॉल्स", "desc": "क्रीमी ग्रेवी में नरम मीटबॉल्स, लिंगनबेरी जैम के साथ।"},
        },
    },
    {
        "id": "roast-prime-rib",
        "country": "US",
        "name": "Classic Roast Prime Rib",
        "cat": "world-food",
        "catLabel": "World Food",
        "veg": False,
        "time": 180,
        "diff": "Medium",
        "servings": 8,
        "alt": "Bone-in prime rib roast with herb crust on a carving board",
        "desc": "Bone-in standing rib roast with a garlic herb crust, slow-roasted and rested for a juicy, perfectly pink interior.",
        "intro": "Prime rib is the American Christmas centrepiece. A standing rib roast with the bones in looks spectacular on the table, and the low-and-slow roasting method is forgiving once you understand temperatures. The herb crust creates a great bark on the outside while the inside stays juicy and pink. Use a meat thermometer for best results as oven temperatures vary. Rest it properly and it will be the best thing on the table.",
        "ing": ["3kg bone-in standing rib roast (3 ribs)", "6 garlic cloves, minced", "2 tbsp fresh rosemary, finely chopped", "2 tbsp fresh thyme leaves", "3 tbsp olive oil", "1 tbsp coarse salt", "1 tsp black pepper", "1 tbsp Dijon mustard"],
        "steps": ["Take the beef out of the fridge 2 hours before roasting so it comes to room temperature. Pat dry with paper towel.", "Mix together the garlic, rosemary, thyme, olive oil, Dijon mustard, salt and pepper to make a paste. Rub this all over the beef, pressing it into the meat.", "Preheat the oven to 230C (210C fan). Place the roast bone-side down in a large roasting tin. Roast at high heat for 20 minutes to form a crust.", "Reduce the heat to 150C (130C fan) and continue roasting for approximately 2 hours, or until an instant-read thermometer inserted into the thickest part reads 52C for medium-rare.", "Remove from the oven, tent loosely with foil, and rest for at least 30 minutes before carving. The temperature will rise to around 57C."],
        "tip": "The resting time is not optional. Carve it too early and all the juices run out. A full 30 minutes of rest is what takes a good roast to a great one.",
        "nutrition": {"calories": 680, "proteinContent": 52, "fatContent": 50, "carbohydrateContent": 2},
        "faq": [
            ["What temperature should prime rib be for medium-rare?", "Pull it from the oven at 52C (125F). After resting for 30 minutes it will reach 57C (135F), which is medium-rare."],
            ["Do I need to tie the roast?", "If the butcher has not already tied it, tie it at 2cm intervals to keep the shape compact and even during roasting."],
            ["Can I prepare the herb crust the night before?", "Yes. Rub the crust on, cover loosely, and refrigerate overnight. The dry rub actually improves the crust. Bring to room temperature before roasting."],
            ["How long does prime rib take per kilogram?", "At 150C, roughly 40 to 45 minutes per kilogram for medium-rare. Always use a thermometer rather than timing alone."],
            ["What do I do with the drippings?", "Make a simple jus by deglazing the hot roasting tin with beef stock, scraping up the brown bits, and simmering for 5 minutes. Strain and serve alongside."],
            ["Can prime rib be reheated?", "Slice it, place in a baking dish with a splash of beef stock, cover tightly with foil, and reheat at 150C for 20 minutes. It reheats well this way."],
        ],
        "lang": {
            "ru": {"name": "Запечённые рёбра прайм-риб", "desc": "Говяжьи рёбра с чесночно-травяной корочкой, медленно запечённые до розовой середины."},
            "hi": {"name": "क्लासिक रोस्ट प्राइम रिब", "desc": "हर्ब क्रस्ट वाला बोन-इन प्राइम रिब, धीमी आंच पर रोस्ट किया।"},
        },
    },
    {
        "id": "german-gluhwein",
        "country": "DE",
        "name": "German Glühwein Spiced Mulled Wine",
        "cat": "drinks",
        "catLabel": "Drinks",
        "veg": True,
        "time": 25,
        "diff": "Easy",
        "servings": 6,
        "alt": "Steaming mugs of German Glühwein mulled wine with cinnamon sticks and orange slices at a Christmas market",
        "desc": "A warming German Christmas market drink of red wine heated with cinnamon, cloves, star anise, and orange peel.",
        "intro": "Glühwein is what you smell first at any German Christmas market. The warm spiced wine hits you a full street away. Making it at home is simple: gentle heat, good spices, and not letting it boil. Use a decent red wine but nothing expensive. The spices do most of the work. This is the drink to have on the table from early December onwards.",
        "ing": ["1 bottle (750ml) dry red wine", "1 orange, sliced into rounds", "1 lemon, zest only", "3 cinnamon sticks", "6 whole cloves", "3 star anise", "2 cardamom pods, lightly crushed", "80g sugar or to taste", "100ml water"],
        "steps": ["Combine the water, sugar, cinnamon sticks, cloves, star anise, cardamom, orange slices and lemon zest in a medium saucepan.", "Heat over medium heat, stirring to dissolve the sugar. Bring to a gentle simmer and cook for 5 minutes to infuse the spices into the syrup.", "Pour in the red wine and heat gently over low heat for 10 to 15 minutes. Do not let it boil or the alcohol will cook off and the flavour becomes harsh.", "Taste and add more sugar if needed. Strain through a fine sieve into mugs and serve immediately with a fresh orange slice and a cinnamon stick to garnish."],
        "tip": "Never let it boil. Keep the heat at the lowest point where you can see steam rising. Boiling makes it bitter and drives off the alcohol. Low and slow is the method.",
        "nutrition": {"calories": 160, "proteinContent": 0, "fatContent": 0, "carbohydrateContent": 14},
        "faq": [
            ["What wine should I use for Glühwein?", "A dry, full-bodied red wine works best. Merlot, Shiraz, or a simple Cabernet Sauvignon are all good. Avoid anything too expensive as the spices will dominate the flavour."],
            ["Can I make Glühwein in advance?", "Yes. Make the spice syrup ahead and store it in the fridge for up to 3 days. Add the wine and reheat gently when ready to serve."],
            ["Can I make an alcohol-free version?", "Replace the wine with grape juice or cranberry juice and reduce the sugar by half as the juice is already sweet."],
            ["How long can I keep Glühwein warm?", "Keep it on the lowest heat for up to 2 hours. After that the flavour starts to degrade. Do not reheat it multiple times."],
            ["What is the difference between Glühwein and mulled wine?", "They are essentially the same drink. Glühwein is the German version, typically made with red wine, cinnamon, cloves, and orange. British mulled wine sometimes includes additional spices like mixed spice."],
            ["Can I use white wine?", "Yes, Weißer Glühwein (white mulled wine) is popular and uses white wine with similar spices. It tends to taste lighter and fruitier."],
        ],
        "lang": {
            "ru": {"name": "Немецкий глинтвейн", "desc": "Пряное подогретое красное вино с корицей, гвоздикой и апельсином."},
            "hi": {"name": "जर्मन ग्लूहवाइन मसाला मुल्ड वाइन", "desc": "दालचीनी, लौंग और संतरे के साथ गर्म जर्मन क्रिसमस वाइन।"},
        },
    },
    {
        "id": "christmas-pavlova",
        "country": "AU",
        "name": "Traditional Christmas Pavlova",
        "cat": "desserts",
        "catLabel": "Desserts",
        "veg": True,
        "time": 100,
        "diff": "Medium",
        "servings": 8,
        "alt": "Christmas pavlova topped with whipped cream, fresh strawberries, kiwi, and passionfruit",
        "desc": "A crisp meringue shell with a soft marshmallow centre, topped with whipped cream and summer fruits for the Australian Christmas table.",
        "intro": "In Australia, Christmas falls in summer, and Pavlova is on the table in practically every home. The meringue should have a papery crust on the outside and a soft, almost chewy centre inside. The key is a low oven, no opening the door, and cooling slowly. Top it with whipped cream and whatever summer fruit is best at the market. Strawberries, kiwi, passionfruit, and mango are the classics.",
        "ing": ["6 large egg whites, at room temperature", "300g caster sugar", "2 tsp cornflour (cornstarch)", "1 tsp white wine vinegar", "1 tsp vanilla extract", "300ml double cream, whipped to soft peaks", "Fresh strawberries, kiwi, passionfruit, and mango to serve"],
        "steps": ["Preheat the oven to 150C (130C fan). Line a large baking tray with baking paper and draw a 24cm circle on it as a guide.", "In a very clean bowl, whisk the egg whites with an electric mixer until stiff peaks form. Add the sugar a tablespoon at a time, whisking well between each addition, until the meringue is thick and glossy. This takes about 10 minutes.", "Fold in the cornflour, vinegar, and vanilla with a large metal spoon. Do not overmix.", "Spoon the meringue onto the circle, building up the edges slightly higher than the centre to create a well for the cream. Smooth the sides.", "Bake for 1 hour and 15 minutes then turn off the oven and leave the meringue inside with the door closed until completely cool. At least 2 hours, ideally overnight.", "Transfer to a serving plate, top with whipped cream and fruit just before serving."],
        "tip": "Make sure your bowl and whisk are completely clean and grease-free before starting. Even a trace of fat will stop the egg whites whipping properly. Wipe the bowl with a cut lemon before you start if you are unsure.",
        "nutrition": {"calories": 280, "proteinContent": 4, "fatContent": 14, "carbohydrateContent": 36},
        "faq": [
            ["Why did my pavlova crack?", "Some cracking is normal and expected as pavlova cools. Major cracking usually happens when the oven is too hot or when the meringue cools too quickly. Always cool it in the switched-off oven with the door closed."],
            ["Can I make pavlova the day before?", "Yes. Make the meringue base the day before and store it in an airtight container or under an overturned bowl at room temperature. Add the cream and fruit just before serving."],
            ["Why did my meringue go chewy?", "A chewy meringue that holds its shape is actually correct for pavlova. It should have a crisp outer shell and a soft, marshmallow-like interior."],
            ["What fruits work best on pavlova?", "Passionfruit pulp, strawberries, kiwi, mango, raspberries, and blueberries all work well. The tartness balances the sweet meringue."],
            ["What do I do if my egg whites will not whip?", "The most common cause is a trace of egg yolk or grease in the bowl. Any fat at all prevents egg whites from forming stiff peaks. Start again with a fresh clean bowl."],
            ["Can I freeze pavlova?", "The meringue base can be frozen for up to 1 month. Freeze uncovered first until solid, then wrap in cling film. Thaw at room temperature and top with cream and fruit just before serving."],
        ],
        "lang": {
            "ru": {"name": "Австралийская рождественская павлова", "desc": "Хрустящее безе с мягкой серединой, взбитыми сливками и летними фруктами."},
            "hi": {"name": "क्रिसमस पावलोवा", "desc": "कुरकुरे मेरिंग्यू में नरम केंद्र, फेंटी क्रीम और ताजे फलों के साथ।"},
        },
    },
    {
        "id": "green-bean-casserole",
        "country": "US",
        "name": "Holiday Green Bean Casserole",
        "cat": "world-food",
        "catLabel": "World Food",
        "veg": True,
        "time": 50,
        "diff": "Easy",
        "servings": 8,
        "alt": "Green bean casserole in a baking dish topped with crispy fried onions fresh from the oven",
        "desc": "Tender green beans baked in a creamy mushroom sauce and topped with crispy French fried onions.",
        "intro": "Green bean casserole has been on the American Christmas and Thanksgiving table since 1955 and shows no sign of going anywhere. It is simple, satisfying, and the crispy onion topping is what everyone reaches for first. Making it from scratch rather than from tins gives you a noticeably better result. The mushroom cream sauce takes about 10 minutes extra and the difference is worth it.",
        "ing": ["700g fresh green beans, trimmed and cut into 5cm pieces", "400g mushrooms, sliced", "1 medium onion, diced", "3 garlic cloves, minced", "300ml double cream", "200ml chicken or vegetable stock", "3 tbsp butter", "2 tbsp plain flour", "Salt and black pepper", "150g crispy fried onions (French's or homemade)"],
        "steps": ["Blanch the green beans in a large pot of boiling salted water for 5 minutes. Drain and immediately plunge into ice water to stop the cooking. Drain again and set aside.", "Melt the butter in a large ovenproof pan or Dutch oven over medium heat. Fry the onion for 5 minutes until softened. Add the garlic and mushrooms and cook for 8 minutes until the mushrooms are golden.", "Sprinkle in the flour and stir for 1 minute. Pour in the stock gradually, stirring, then add the cream. Simmer for 3 to 4 minutes until the sauce thickens. Season with salt and pepper.", "Preheat the oven to 190C (170C fan). Add the blanched green beans to the sauce and stir to combine.", "Scatter half the crispy onions over the top and bake for 20 minutes until bubbling. Remove from the oven, top with the remaining onions, and bake for a further 5 minutes. Serve hot."],
        "tip": "Do not skip blanching the green beans first. If you add them raw, they will not cook through properly and will still be tough when the dish comes out of the oven.",
        "nutrition": {"calories": 220, "proteinContent": 5, "fatContent": 14, "carbohydrateContent": 20},
        "faq": [
            ["Can I use canned green beans?", "Fresh or frozen give a much better texture. Canned beans are very soft and can turn mushy in the oven. If you use canned, skip the blanching step."],
            ["Can I prepare it the day before?", "Yes. Assemble everything except the crispy onion topping, cover, and refrigerate overnight. Add the onions just before baking."],
            ["What if I do not have crispy fried onions?", "Slice onions thinly, coat in seasoned flour, and shallow-fry until golden and crispy. Drain on paper towel. They are easy to make and taste better than the shop-bought version."],
            ["Can I make it vegetarian?", "Use vegetable stock instead of chicken stock and it is fully vegetarian. Check the crispy onions also contain no meat-derived ingredients."],
            ["How do I reheat leftovers?", "Cover the dish tightly with foil and reheat at 180C for 20 minutes. The crispy topping will soften. Add fresh crispy onions on top after reheating to restore the crunch."],
            ["Can I freeze green bean casserole?", "It is best not to freeze it as the cream sauce can separate and the beans become very soft. It keeps well in the fridge for 3 days and reheats better that way."],
        ],
        "lang": {
            "ru": {"name": "Запеканка из стручковой фасоли", "desc": "Стручковая фасоль в сливочно-грибном соусе с хрустящим луком."},
            "hi": {"name": "ग्रीन बीन कैसरोल", "desc": "मशरूम क्रीम सॉस में हरी बीन्स, क्रिस्पी फ्राइड प्याज के साथ।"},
        },
    },
    {
        "id": "crispy-roast-potatoes",
        "country": "GB",
        "name": "Crispy Golden Roast Potatoes",
        "cat": "world-food",
        "catLabel": "World Food",
        "veg": True,
        "time": 90,
        "diff": "Easy",
        "servings": 6,
        "alt": "Crispy golden roast potatoes on a baking tray scattered with rosemary and sea salt",
        "desc": "Floury potatoes parboiled until fluffy, roughed up at the edges, and roasted in hot fat until shatteringly crispy.",
        "intro": "Crispy roast potatoes are non-negotiable at a British Christmas dinner. Everyone has an opinion on the method and the fat. Goose fat gives the best flavour but vegetable oil or duck fat both work well. The two things that actually matter are using a floury potato variety and roughing up the surface after parboiling. Those rough, chalky edges are where the crispiness comes from.",
        "ing": ["1.5kg Maris Piper or King Edward potatoes, peeled and cut into large chunks", "4 tbsp goose fat or vegetable oil", "1 head garlic, broken into unpeeled cloves", "4 sprigs fresh rosemary", "Flaky sea salt", "Black pepper"],
        "steps": ["Preheat the oven to 220C (200C fan). Put a large roasting tin with the goose fat or oil in the oven to heat up.", "Bring a large pot of well-salted water to the boil. Add the potato chunks and parboil for 8 to 10 minutes until the outside is just beginning to soften. Drain well.", "Return the potatoes to the empty pot and shake it vigorously with the lid on for 10 seconds. This roughs up the edges. Season with salt and pepper.", "Very carefully tip the potatoes into the hot fat. Turn them to coat each one and arrange them cut-side down in a single layer. Scatter over the garlic and rosemary.", "Roast for 45 to 55 minutes, turning once halfway through, until deep golden and crisp all over. Drain on paper towel for 2 minutes, season with flaky salt, and serve immediately."],
        "tip": "The fat must be smoking hot when the potatoes go in. If the fat is not hot enough the potatoes absorb it and go greasy instead of crispy. Heat the fat in the oven for at least 10 minutes before adding the potatoes.",
        "nutrition": {"calories": 260, "proteinContent": 4, "fatContent": 12, "carbohydrateContent": 36},
        "faq": [
            ["What is the best potato for roasting?", "Maris Piper and King Edward are the British standard. They are floury and high in starch, which gives fluffy insides and crispy outsides. Waxy potatoes do not crisp as well."],
            ["What fat is best for roast potatoes?", "Goose fat gives the best flavour and crispiness. Duck fat is a close second. Good vegetable oil works well and keeps them vegan."],
            ["Why are my roast potatoes not crispy?", "Usually the fat was not hot enough, the potatoes were not roughed up enough after parboiling, or the tray was overcrowded. Give them space so they roast rather than steam."],
            ["Can I parboil them the day before?", "Yes. Parboil, rough up, and cool completely. Keep them uncovered in the fridge overnight. The surface dries out further which helps them crisp better the next day."],
            ["How long do roast potatoes take?", "At 220C, 45 to 55 minutes is typical. Turn them once at the halfway point and do not rush them. They should be deep golden, not pale."],
            ["Can I freeze roast potatoes?", "Freeze them after parboiling and roughing up, before roasting. Spread out on a tray to freeze, then bag up. Roast from frozen at 220C for 55 to 60 minutes."],
        ],
        "lang": {
            "ru": {"name": "Хрустящий жареный картофель", "desc": "Картофель, обжаренный в жире до хрустящей золотистой корочки."},
            "hi": {"name": "क्रिस्पी गोल्डन रोस्ट आलू", "desc": "परबॉयल्ड आलू को गर्म चर्बी में कुरकुरा सुनहरा भुना।"},
        },
    },
    {
        "id": "candied-sweet-potatoes",
        "country": "US",
        "name": "Southern Candied Sweet Potatoes",
        "cat": "world-food",
        "catLabel": "World Food",
        "veg": True,
        "time": 60,
        "diff": "Easy",
        "servings": 6,
        "alt": "Candied sweet potatoes in a cast iron skillet glazed with brown sugar butter sauce",
        "desc": "Thick sweet potato rounds slow-cooked on the stovetop in a rich brown sugar and butter glaze until tender and caramelised.",
        "intro": "Candied sweet potatoes are a Southern US staple at Christmas and Thanksgiving. Unlike the marshmallow-topped casserole version, this stovetop method cooks the sweet potatoes directly in the butter and brown sugar glaze, letting them absorb it slowly as they caramelise. The result is rich, sticky, and deeply sweet with a slight spice from the cinnamon and nutmeg. They are very simple to make and unapologetically indulgent.",
        "ing": ["1kg sweet potatoes, peeled and cut into 1.5cm rounds", "150g dark brown sugar", "80g unsalted butter", "1 tsp ground cinnamon", "1/4 tsp ground nutmeg", "1/4 tsp vanilla extract", "Pinch of salt", "60ml water"],
        "steps": ["Melt the butter in a large wide pan over medium heat. Add the brown sugar, cinnamon, nutmeg, salt, vanilla, and water. Stir together until the sugar dissolves and the mixture begins to simmer.", "Add the sweet potato rounds in a single layer. Spoon some of the glaze over each piece.", "Reduce the heat to medium-low, cover the pan, and cook for 20 minutes, turning the sweet potatoes once halfway through.", "Remove the lid, increase the heat to medium, and continue cooking for 15 to 20 minutes, spooning the glaze over regularly, until the potatoes are very tender and the glaze is thick and sticky.", "Transfer to a serving dish and spoon over all the glaze from the pan."],
        "tip": "Do not rush the last step without the lid. This is where the glaze reduces and coats the potatoes properly. Keep spooning the glaze over them every few minutes so it sticks.",
        "nutrition": {"calories": 310, "proteinContent": 3, "fatContent": 12, "carbohydrateContent": 50},
        "faq": [
            ["What is the difference between candied sweet potatoes and sweet potato casserole?", "Candied sweet potatoes are cooked on the stovetop in a butter and brown sugar glaze. Sweet potato casserole is baked and often topped with marshmallows or a pecan crumble."],
            ["Can I use the oven instead of the stovetop?", "Yes. Arrange the sweet potatoes in a baking dish, pour the glaze over, cover with foil, and bake at 190C for 30 minutes. Remove the foil and bake for another 20 minutes, basting halfway through."],
            ["What sweet potato variety is best?", "Garnet and Beauregard varieties have the sweetest flavour and hold their shape well during cooking. Avoid varieties that are too dry and starchy."],
            ["Can I prepare them in advance?", "Cook them fully and refrigerate for up to 2 days. Reheat on the stovetop over low heat with a splash of water, or in the oven covered with foil."],
            ["Can I add orange juice to the glaze?", "Yes. Replace the water with fresh orange juice for a citrus note that balances the sweetness very well."],
            ["Are candied sweet potatoes vegan?", "They contain butter so they are not vegan. Use vegan butter or coconut oil as a substitute and they will work well."],
        ],
        "lang": {
            "ru": {"name": "Засахаренный батат по-южному", "desc": "Кружочки батата, медленно приготовленные в глазури из коричневого сахара и масла."},
            "hi": {"name": "सदर्न कैंडिड स्वीट पोटेटो", "desc": "भूरे शक्कर और मक्खन की ग्लेज़ में पकाए गए शकरकंद।"},
        },
    },
    {
        "id": "white-chocolate-fudge",
        "country": "US",
        "name": "Classic White Chocolate Fudge",
        "cat": "desserts",
        "catLabel": "Desserts",
        "veg": True,
        "time": 20,
        "diff": "Easy",
        "servings": 24,
        "alt": "White chocolate fudge squares dusted with crushed candy cane on a marble surface",
        "desc": "Smooth, creamy white chocolate fudge made with condensed milk, quick to set and easy to cut into gift-worthy squares.",
        "intro": "White chocolate fudge is a staple Christmas sweet across the US and UK. It sets up firm, cuts cleanly into squares, and lasts well in the fridge making it ideal for gifting. The condensed milk method is foolproof compared to traditional sugar thermometer fudge. You can flavour it in dozens of ways but the classic version with just white chocolate and vanilla is the best.",
        "ing": ["400g good white chocolate, finely chopped", "1 can (397g) sweetened condensed milk", "1 tsp vanilla extract", "Pinch of salt", "Optional: crushed candy cane, dried cranberries, or chopped pistachios for decoration"],
        "steps": ["Line a 20cm square tin with baking paper, leaving an overhang on two sides.", "Put the chopped white chocolate and sweetened condensed milk in a heatproof bowl set over a pan of barely simmering water. Do not let the base of the bowl touch the water.", "Stir constantly with a rubber spatula until the chocolate is completely melted and the mixture is smooth and thick. This takes 5 to 8 minutes.", "Remove from the heat. Stir in the vanilla extract and salt.", "Pour into the prepared tin and smooth the top. Scatter over your chosen decoration if using. Refrigerate for at least 3 hours until completely set.", "Lift out using the paper overhang and cut into small squares with a warm dry knife."],
        "tip": "Use a good quality white chocolate with real cocoa butter listed in the ingredients. Cheap white chocolate chips contain vegetable fat instead of cocoa butter and will not set properly.",
        "nutrition": {"calories": 190, "proteinContent": 3, "fatContent": 9, "carbohydrateContent": 24},
        "faq": [
            ["Why did my fudge not set?", "Usually the chocolate-to-condensed-milk ratio is off, or cheap white chocolate was used. White chocolate without real cocoa butter does not set firmly. Use good quality chocolate."],
            ["How long does white chocolate fudge keep?", "It keeps in an airtight container in the fridge for up to 2 weeks. Layer the pieces between sheets of baking paper to prevent sticking."],
            ["Can I freeze white chocolate fudge?", "Yes. Wrap individual pieces or the whole slab in cling film and freeze for up to 3 months. Thaw in the fridge overnight."],
            ["Can I add flavourings?", "Peppermint extract, raspberry jam, lemon zest, or crushed Oreos all work well. Add flavouring after removing from the heat. Keep extracts to 1/2 tsp as they can overpower."],
            ["Why is my fudge grainy?", "Graininess in condensed milk fudge is unusual. It can happen if the mixture gets too hot or if the chocolate seizes. Keep the heat very low and stir continuously."],
            ["What is the best way to cut fudge cleanly?", "Use a sharp knife warmed in hot water and dried. Score it into squares first with a lightly wet knife, then cut all the way through. Warm the knife between cuts."],
        ],
        "lang": {
            "ru": {"name": "Белый шоколадный фадж", "desc": "Нежный белый шоколадный фадж на сгущённом молоке, нарезанный квадратами."},
            "hi": {"name": "क्लासिक व्हाइट चॉकलेट फज", "desc": "कंडेंस्ड मिल्क से बना आसान सफेद चॉकलेट फज।"},
        },
    },
    {
        "id": "christmas-fruitcake",
        "country": "GB",
        "name": "Traditional Christmas Fruitcake",
        "cat": "desserts",
        "catLabel": "Desserts",
        "veg": True,
        "time": 240,
        "diff": "Medium",
        "servings": 16,
        "alt": "Dark dense Christmas fruitcake studded with dried fruit and glazed with apricot jam on a cake stand",
        "desc": "A dense, dark fruit cake made with brandy-soaked mixed dried fruit, spices, and almonds, baked low and slow for a moist, rich result.",
        "intro": "Traditional British Christmas fruitcake is a labour of love that improves with time. The fruit needs at least 24 hours of soaking and the cake itself benefits from being made weeks or even months before Christmas and fed with brandy as it matures. It is not a quick bake but the result is completely different from anything you can buy in a supermarket. The texture is dense, the flavour is deep, and a single slice goes a long way.",
        "ing": ["500g mixed dried fruit (raisins, sultanas, currants, glacé cherries)", "100g mixed peel", "200ml brandy or dark rum, plus extra for feeding", "150g unsalted butter", "150g dark brown sugar", "3 large eggs", "150g plain flour", "1 tsp mixed spice", "1 tsp cinnamon", "50g ground almonds", "50g whole almonds", "Zest of 1 orange and 1 lemon"],
        "steps": ["The night before, combine all the dried fruit and mixed peel in a large bowl. Pour over the brandy or rum, stir well, cover, and leave to soak overnight or for up to 48 hours.", "Preheat the oven to 150C (130C fan). Line a 20cm round deep cake tin with a double layer of greaseproof paper.", "Beat the butter and sugar together until pale and fluffy. Add the eggs one at a time, beating well between each addition.", "Fold in the flour, mixed spice, cinnamon, and ground almonds until just combined. Add the soaked fruit and all its liquid, the citrus zest, and the whole almonds. Stir until evenly mixed.", "Spoon into the prepared tin and level the top. Bake for 2.5 to 3 hours. Check it is done by inserting a skewer into the centre. It should come out clean.", "Leave in the tin to cool completely. Once cool, prick the top all over with a skewer and spoon over a tablespoon of brandy. Wrap in greaseproof paper and foil and store in a cool dark place. Feed with a tablespoon of brandy every 1 to 2 weeks until Christmas."],
        "tip": "Do not rush the soaking. The longer the fruit soaks in the brandy, the plumper and more flavourful the cake will be. 48 hours of soaking is better than 24 hours.",
        "nutrition": {"calories": 390, "proteinContent": 5, "fatContent": 15, "carbohydrateContent": 62},
        "faq": [
            ["How far in advance can I make Christmas fruitcake?", "Up to 3 months ahead. The cake improves significantly as it matures and absorbs the brandy. Feeding it weekly with a tablespoon of brandy deepens the flavour."],
            ["What does feeding the cake mean?", "Feeding is the process of pouring a small amount of brandy or rum over the cooled cake every week or two. It keeps the cake moist and enriches the flavour."],
            ["Can I make it without alcohol?", "Yes. Soak the fruit in strong cold black tea, orange juice, or apple juice instead of brandy. The cake will be less rich but it still works well and stores for 2 to 3 weeks."],
            ["Why did my fruitcake sink in the middle?", "The most common causes are opening the oven door too early, using too much raising agent (not needed here), or underbaking. Bake it fully and test with a skewer before removing."],
            ["How do I know when the cake is done?", "Insert a skewer or thin knife into the very centre of the cake. If it comes out clean with no batter stuck to it, the cake is done. If batter clings to it, bake for another 15 minutes and test again."],
            ["How should I store fruitcake?", "Wrap in a double layer of greaseproof paper and then foil. Store in a cool, dark, dry cupboard. Never refrigerate it as the cold dries it out. Properly stored and fed, it keeps for months."],
        ],
        "lang": {
            "ru": {"name": "Традиционный рождественский кекс с фруктами", "desc": "Плотный тёмный фруктовый кекс с бренди, специями и сухофруктами."},
            "hi": {"name": "ट्रेडिशनल क्रिसमस फ्रूटकेक", "desc": "ब्रांडी में भिगोए सूखे मेवों से बना घना, गहरे रंग का क्रिसमस केक।"},
        },
    },
]

# ── 1. nutrition.json ─────────────────────────────────────────────────────────
with open("nutrition.json", "r", encoding="utf-8") as f:
    nutrition = json.load(f)
for item in ITEMS:
    nutrition[item["id"]] = item["nutrition"]
with open("nutrition.json", "w", encoding="utf-8") as f:
    json.dump(nutrition, f, indent=2, ensure_ascii=False)
print("Updated nutrition.json")

# ── 2. recipe_dates.json ──────────────────────────────────────────────────────
with open("recipe_dates.json", "r", encoding="utf-8") as f:
    dates = json.load(f)
if "article" not in dates:
    dates["article"] = {}
for item in ITEMS:
    dates["article"][item["id"]] = {
        "published": DATE,
        "modified":  DATE,
        "source":    "curated Christmas release",
    }
with open("recipe_dates.json", "w", encoding="utf-8") as f:
    json.dump(dates, f, indent=2, ensure_ascii=False)
print("Updated recipe_dates.json")

# ── 3. index.html ─────────────────────────────────────────────────────────────
with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

def _find_block(src, var_name):
    m = re.search(r'(?:var|const|let)\s+' + re.escape(var_name) + r'\s*=\s*', src)
    if not m:
        raise ValueError(f"{var_name} not found in index.html")
    start = m.end()
    data, end = build_site.parse_js_literal(src, start)
    return start, end, data

r_start, r_end, r_block = _find_block(content, "RECIPES")
e_start, e_end, e_block = _find_block(content, "EXTRA")
l_start, l_end, l_block = _find_block(content, "LANG_DATA")
d_start, d_end, d_block = _find_block(content, "IMG_DIMS")

print(f"RECIPES: {len(r_block)}, EXTRA: {len(e_block)}, LANG_DATA keys: {list(l_block.keys())[:3]}...")

existing_ids = {r["id"] for r in r_block}
new_recipes = []

for item in ITEMS:
    rid = item["id"]
    if rid not in existing_ids:
        new_recipes.append({
            "id":       rid,
            "country":  item["country"],
            "name":     item["name"],
            "cat":      item["cat"],
            "catLabel": item["catLabel"],
            "veg":      item["veg"],
            "time":     item["time"],
            "diff":     item["diff"],
            "servings": item["servings"],
            "img":      f"assets/{rid}.webp",
            "alt":      item["alt"],
            "desc":     item["desc"],
            "intro":    item["intro"],
            "ing":      item["ing"],
            "steps":    item["steps"],
            "tip":      item["tip"],
            "published": DATE,
            "shape":    "landscape",
        })
    # EXTRA (en sub-key)
    e_block[rid] = {
        "en": {
            "desc":  item["desc"],
            "intro": item["intro"],
            "ing":   item["ing"],
            "steps": item["steps"],
            "tip":   item["tip"],
            "alt":   item["alt"],
            "faq":   item["faq"],
        }
    }
    # LANG_DATA  (keyed by lang code or by recipe id?)
    sample_key = next(iter(l_block))
    if sample_key in ("ru", "hi", "en"):  # keyed by lang code
        for lc, td in item["lang"].items():
            if lc not in l_block:
                l_block[lc] = {}
            l_block[lc][rid] = td
    else:  # keyed by recipe id
        l_block[rid] = item["lang"]
    # IMG_DIMS
    d_block[f"assets/{rid}.webp"]           = [1792, 1344]
    d_block[f"{rid}.webp"]                   = [1792, 1344]
    d_block[f"assets/thumbs/{rid}-600.webp"] = [600, 450]
    d_block[f"{rid}-600.webp"]               = [600, 450]

r_block = new_recipes + r_block
print(f"Injecting {len(new_recipes)} new recipes → total {len(r_block)}")

# Replace blocks from bottom-up so offsets stay valid
patches = [
    (r_start, r_end, json.dumps(r_block, ensure_ascii=False)),
    (e_start, e_end, json.dumps(e_block, ensure_ascii=False)),
    (l_start, l_end, json.dumps(l_block, ensure_ascii=False)),
    (d_start, d_end, json.dumps(d_block, ensure_ascii=False)),
]
patches.sort(key=lambda x: x[0], reverse=True)

out = content
for s, e, rep in patches:
    out = out[:s] + rep + out[e:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(out)
print("index.html updated successfully")
