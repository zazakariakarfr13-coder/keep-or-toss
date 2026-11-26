"""Français : produits laitiers."""

TR = {
    "butter": {
        "name": "Beurre",
        "question": "Combien de temps se garde le beurre ?",
        "description": "Le beurre se garde 1 à 2 mois au réfrigérateur, 6 à 9 mois au congélateur "
                       "et 1 à 2 jours à température ambiante. Voici comment le garder frais.",
        "notes": {
            "fridge": "À compter du jour de l’achat.",
            "counter": "Dans un beurrier fermé, loin de la cuisinière et du soleil.",
        },
        "why": "Le beurre est surtout fait de matière grasse avec très peu d’eau : les microbes s’y développent lentement. "
               "Le vrai problème, c’est que la graisse rancit peu à peu et prend les odeurs du réfrigérateur.",
        "spoiled_signs": [
            "Il sent l’aigre, le fromage ou la vieille peinture. C’est de la graisse rance.",
            "L’extérieur est d’un jaune plus foncé que l’intérieur. Vous pouvez gratter cette fine couche sombre.",
            "Vous voyez de la moisissure. Jetez toute la plaquette.",
            "Il a un goût amer ou savonneux, même s’il sent bon.",
        ],
        "how_to_store": [
            "Gardez-le dans son papier ou son aluminium, ou dans un beurrier fermé.",
            "Éloignez-le des oignons, du poisson et des autres odeurs fortes. Le beurre les absorbe.",
            "Ne sortez que ce que vous utiliserez en un jour ou deux. Gardez le reste au réfrigérateur.",
            "Le beurre salé tient un peu plus longtemps hors du frigo que le doux, car le sel ralentit l’altération.",
        ],
        "common_mistake": "Laisser un beurrier à côté de la cuisinière ou au soleil devant une fenêtre. La chaleur fait fondre "
                          "le beurre et le fait rancir en quelques heures, pas en quelques jours. Un coin frais et sombre du plan de "
                          "travail convient. Une cuisine chaude en été, non : utilisez le réfrigérateur quand il fait chaud.",
        "freezing": "Le beurre se congèle très bien. Laissez-le dans son emballage et ajoutez un sac de congélation ou de "
                    "l’aluminium par-dessus. Il garde son meilleur goût 6 à 9 mois. Décongelez-le une nuit au réfrigérateur, "
                    "ou râpez le beurre congelé directement dans une pâte brisée ou une pâte à biscuits.",
    },
    "yogurt": {
        "name": "Yaourt",
        "question": "Combien de temps se garde le yaourt ?",
        "description": "Le yaourt se garde 1 à 2 semaines au réfrigérateur et 1 à 2 mois au congélateur. "
                       "Un yaourt moisi va à la poubelle. Voici comment savoir s’il est gâté.",
        "notes": {"counter": "Seulement 1 heure si la pièce dépasse {temp:90}."},
        "why": "Le yaourt est plein de bons ferments vivants, et son goût acidulé vient de l’acide. Cela le garde frais un "
               "moment, mais des moisissures et des levures peuvent quand même s’y développer, et elles s’étendent sous la surface.",
        "spoiled_signs": [
            "De la moisissure, même une seule petite tache. Jetez tout le pot. Ne la retirez pas à la cuillère.",
            "Il sent la levure ou le vieux fromage au lieu d’une odeur fraîche et acidulée.",
            "Le couvercle est bombé, ou le yaourt pétille.",
            "Un peu de liquide clair sur le dessus, c’est normal. C’est du petit-lait : vous pouvez le remélanger.",
        ],
        "how_to_store": [
            "Rangez-le sur une étagère du réfrigérateur, pas dans la porte, où la température varie beaucoup.",
            "Prenez une cuillère propre à chaque fois. Une cuillère léchée apporte les microbes de la bouche dans le pot.",
            "Remettez le couvercle tout de suite pour qu’il ne prenne pas les odeurs du réfrigérateur.",
            "Emportez les yaourts au travail ou à l’école dans une boîte à repas avec un pain de glace.",
        ],
        "common_mistake": "Gratter une tache de moisissure sur le dessus et manger le reste. Le yaourt est mou et humide : les "
                          "racines de la moisissure et les microbes qui poussent avec elle descendent dans le pot, là où on ne les "
                          "voit pas. L’USDA indique qu’un yaourt moisi doit être jeté.",
        "freezing": "Le yaourt se congèle 1 à 2 mois. Les ferments vivants survivent, mais la texture devient granuleuse à la "
                    "décongélation : le yaourt congelé convient surtout aux smoothies, à la pâtisserie et aux sauces. Pour un en-cas, "
                    "congelez des cuillerées sur un plateau pour faire de petites gouttes de yaourt.",
    },
    "cheddar-cheese": {
        "name": "Cheddar",
        "question": "Combien de temps se garde le cheddar ?",
        "description": "Un bloc de cheddar entamé se garde 3 à 4 semaines au réfrigérateur, et un bloc fermé environ 6 mois. "
                       "Une petite tache de moisissure sur un fromage à pâte dure peut être coupée.",
        "notes": {
            "fridge": "Bloc entamé. Fermé : environ 6 mois.",
            "counter": "Plateaux de fromages et boîtes à repas : 2 heures, puis retour au réfrigérateur.",
        },
        "why": "Un fromage à pâte dure comme le cheddar contient peu d’eau et beaucoup de sel : les microbes s’y développent très "
               "lentement. C’est pour cela qu’il se garde des semaines une fois entamé, alors qu’un fromage à pâte molle se garde quelques jours.",
        "spoiled_signs": [
            "Des taches de moisissure duveteuses. Sur un bloc dur, coupez-les (voir plus bas). Sur du cheddar râpé ou en tranches, jetez-le.",
            "Une odeur aigre, d’ammoniaque ou de pourri, plus forte que son odeur piquante normale.",
            "Une surface visqueuse.",
            "Des cristaux blancs qui croquent, c’est normal. Ils se forment quand le cheddar vieillit.",
        ],
        "how_to_store": [
            "Couvrez la face coupée avec du papier ciré ou du papier cuisson, puis mettez-le dans un sac ou une boîte sans serrer.",
            "Rangez-le dans le bac à fromages ou à légumes, où il reste froid et humide.",
            "Changez l’emballage après chaque utilisation. Un vieux film plastique retient des zones humides où la moisissure démarre.",
            "Le cheddar râpé ou en tranches se gâte plus vite qu’un bloc : utilisez-le en premier.",
        ],
        "common_mistake": "Jeter un bloc entier pour une petite tache de moisissure. L’USDA indique qu’un fromage à pâte dure peut "
                          "être sauvé : coupez au moins {inch:1} autour et en dessous de la tache, sans que le couteau touche la "
                          "moisissure. Puis emballez le reste dans du papier neuf. Cela ne vaut que pour les fromages à pâte dure, "
                          "pas pour les fromages à pâte molle.",
        "freezing": "Le cheddar se congèle environ 6 mois, mais il devient friable. Râpez-le d’abord, congelez-le à plat dans un sac, "
                    "et utilisez-le directement sorti du congélateur en cuisine : gratins de pâtes, omelettes, soupes et croque-monsieur. "
                    "Ne comptez pas dessus pour de belles tranches sur un plateau de fromages.",
    },
}
