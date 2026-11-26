"""Français : restes et plats cuisinés, œufs. Mêmes chiffres que l’anglais (vérifié au build)."""

TR = {
    "cooked-rice": {
        "name": "Riz cuit",
        "question": "Combien de temps se garde le riz cuit ?",
        "description": "Le riz cuit se garde 3 à 4 jours au réfrigérateur et 3 à 4 mois au congélateur. "
                       "Voici comment savoir s’il est gâté.",
        "notes": {
            "fridge": "Réglez votre réfrigérateur à {temp:40} ou moins.",
            "counter": "Seulement 1 heure si la pièce dépasse {temp:90}.",
        },
        "why": "Le riz peut porter de minuscules spores qui résistent à la cuisson. Si le riz reste tiède, elles peuvent "
               "produire une toxine que le réchauffage ne détruit pas. Il faut donc le refroidir vite et ne pas le garder trop longtemps.",
        "spoiled_signs": [
            "Il sent l’aigre ou une odeur bizarre.",
            "Il devient visqueux ou collant d’une façon inhabituelle.",
            "Vous voyez de la moisissure : des taches duveteuses vertes, noires, blanches ou roses.",
            "Il est au réfrigérateur depuis plus de 4 jours, même s’il a l’air bon. "
            "Les microbes les plus dangereux ne changent ni l’aspect ni l’odeur du riz.",
        ],
        "how_to_store": [
            "Mettez-le au réfrigérateur dans les 2 heures qui suivent la cuisson.",
            "Étalez le riz chaud sur un plateau ou dans une boîte large et peu profonde pour qu’il refroidisse vite. "
            "Une casserole profonde reste chaude au centre pendant des heures.",
            "Utilisez une boîte qui ferme bien et notez la date dessus.",
            "Réchauffez-le jusqu’à ce qu’il soit bien chaud et fumant à cœur, à {temp:165}.",
        ],
        "common_mistake": "Laisser la casserole de riz refroidir sur la cuisinière toute la nuit. Cela semble sans risque "
                          "puisque le riz est cuit, mais les spores se réveillent pendant qu’il refroidit lentement. "
                          "Le réchauffer le lendemain ne règle rien : un riz resté dehors toute la nuit va à la poubelle.",
        "freezing": "Le riz se congèle bien. Mettez-le à plat dans des sacs de congélation, chassez l’air et notez la date. "
                    "Consommez-le dans les 3 à 4 mois pour le meilleur goût. Il reste sûr plus longtemps s’il reste congelé, "
                    "mais il se dessèche. Décongelez-le au réfrigérateur, ou réchauffez-le directement congelé avec un peu d’eau. "
                    "L’application USDA FoodKeeper indique jusqu’à 6 jours au réfrigérateur pour le riz cuit. Nous suivons la règle "
                    "de l’USDA des 3 à 4 jours pour tous les restes, car c’est la plus prudente des deux.",
    },
    "cooked-chicken": {
        "name": "Poulet cuit",
        "question": "Combien de temps se garde le poulet cuit ?",
        "description": "Le poulet cuit se garde 3 à 4 jours au réfrigérateur et 3 à 4 mois au congélateur. "
                       "Voici comment conserver les restes et le poulet rôti sans risque.",
        "notes": {
            "fridge": "Restes, poulet rôti du commerce et plats au poulet.",
            "counter": "Seulement 1 heure si la pièce dépasse {temp:90}.",
        },
        "why": "La cuisson tue la plupart des microbes, mais d’autres se déposent sur le poulet dès qu’il refroidit. "
               "Certains se multiplient même au réfrigérateur : le compte à rebours commence le jour de la cuisson.",
        "spoiled_signs": [
            "Il sent l’aigre, l’œuf pourri, ou simplement pas normal.",
            "La surface est visqueuse ou collante.",
            "Il a des taches grises ou vertes, ou de la moisissure.",
            "Il est au réfrigérateur depuis plus de 4 jours. Beaucoup de microbes qui causent des intoxications alimentaires ne donnent aucune odeur.",
        ],
        "how_to_store": [
            "Mettez-le au réfrigérateur dans les 2 heures qui suivent la cuisson ou l’achat s’il était chaud.",
            "Détachez la viande d’un poulet entier et rangez-la dans des boîtes peu profondes. Elle refroidit plus vite ainsi.",
            "Notez la date sur la boîte.",
            "Réchauffez-le jusqu’à ce qu’il soit bien chaud et fumant à cœur, à {temp:165}.",
        ],
        "common_mistake": "Laisser un poulet rôti du commerce dans sa cloche en plastique chaude sur le plan de travail toute la soirée. "
                          "On a l’impression qu’il reste chaud, mais il refroidit jusqu’à la zone de danger en une heure ou deux. "
                          "Mangez ce que vous voulez, puis mettez le reste au réfrigérateur tout de suite.",
        "freezing": "Le poulet cuit se congèle bien. Retirez les os, mettez la viande dans des sacs de congélation avec un peu de bouillon "
                    "ou de sauce pour qu’elle reste moelleuse, et chassez l’air. Consommez-le dans les 3 à 4 mois. "
                    "Il est parfait sorti du congélateur dans les soupes, les wraps et le riz sauté.",
    },
    "pizza": {
        "name": "Restes de pizza",
        "question": "Combien de temps se garde une pizza entamée ?",
        "description": "Les restes de pizza se gardent 3 à 4 jours au réfrigérateur et 1 à 2 mois au congélateur. "
                       "Une pizza restée dehors toute la nuit doit être jetée. Voici pourquoi.",
        "notes": {"counter": "Seulement 1 heure si la pièce dépasse {temp:90}."},
        "why": "Une pizza porte du fromage, de la viande et de la sauce, et tout cela se gâte. "
               "Une part n’est pas plus sûre que l’ingrédient le plus fragile qu’elle porte.",
        "spoiled_signs": [
            "Le fromage ou la pâte montre de la moisissure. Jetez toute la part, pas seulement la tache.",
            "Elle sent l’aigre ou une odeur anormale.",
            "La garniture est visqueuse.",
            "La pâte est dure comme de la pierre. Ce n’est pas un problème de sécurité, juste une part sèche.",
        ],
        "how_to_store": [
            "Sortez les parts du carton. Le carton laisse passer l’air et la pizza se dessèche.",
            "Empilez les parts avec du papier entre elles dans un sac ou une boîte fermés.",
            "Mettez la pizza au réfrigérateur dans les 2 heures qui suivent la livraison.",
            "Réchauffez les parts dans une poêle chaude ou au four pour une pâte croustillante. Le micro-ondes la ramollit.",
            "Vous en avez commandé trop exprès ? Congelez ces parts le premier jour, pas le quatrième. Elles auront bien meilleur goût.",
        ],
        "common_mistake": "Laisser le carton sur la table après une fête et manger une part froide au petit-déjeuner. "
                          "La pizza froide, ça va. Une pizza qui a passé la nuit à température ambiante, non : le fromage et "
                          "la viande sont restés des heures dans la plage de température où les microbes se multiplient le plus vite.",
        "freezing": "Emballez chaque part dans du papier aluminium ou du film, puis mettez-les toutes dans un sac de congélation. "
                    "Elles gardent leur goût 1 à 2 mois. Faites-les cuire directement congelées dans un four chaud pendant environ "
                    "10 minutes, sans décongélation.",
    },
    "soup": {
        "name": "Soupe",
        "question": "Combien de temps se garde la soupe au réfrigérateur ?",
        "description": "La soupe et les ragoûts faits maison se gardent 3 à 4 jours au réfrigérateur et 2 à 3 mois au congélateur. "
                       "Voici comment refroidir une grande marmite sans risque.",
        "notes": {
            "fridge": "Soupes et ragoûts, avec ou sans viande.",
            "counter": "Seulement 1 heure si la pièce dépasse {temp:90}.",
        },
        "why": "Une grande marmite de soupe garde sa chaleur pendant des heures. En refroidissant lentement, elle traverse la plage "
               "tiède où les microbes se multiplient le plus vite. Le risque vient du refroidissement, pas du réfrigérateur.",
        "spoiled_signs": [
            "Une odeur aigre, ou un goût plus piquant que d’habitude.",
            "Des bulles ou un pétillement alors que la soupe est froide. Cela veut dire que quelque chose s’y développe.",
            "De la moisissure à la surface ou sur le bord de la boîte.",
            "Une couche visqueuse, ou un aspect trouble dans une soupe qui était claire.",
        ],
        "how_to_store": [
            "Répartissez une grande marmite dans de petites boîtes peu profondes pour que chacune refroidisse vite.",
            "Mettez-les au réfrigérateur dans les 2 heures qui suivent la cuisson. Des boîtes encore tièdes peuvent aller au réfrigérateur.",
            "Réchauffez seulement le bol que vous allez manger, et portez-le à pleine ébullition ou à {temp:165}.",
            "Les soupes à la crème ou aux fruits de mer sont les plus fragiles : mangez-les en premier.",
        ],
        "common_mistake": "Laisser toute la marmite refroidir sur la cuisinière pendant la nuit, puis la mettre au réfrigérateur le matin. "
                          "Elle a alors passé des heures dans la zone de danger. La refaire bouillir tue les microbes, mais pas certaines "
                          "toxines qu’ils laissent derrière eux : une marmite restée dehors toute la nuit doit être jetée.",
        "freezing": "La soupe se congèle très bien pendant 2 à 3 mois. Laissez un peu d’espace en haut de chaque boîte, car elle gonfle "
                    "en congelant. Les soupes avec des pâtes ou des pommes de terre deviennent molles : congelez la soupe sans elles et "
                    "ajoutez-les fraîches au réchauffage. Les soupes à la crème peuvent se séparer ; remuez-les vivement en les réchauffant.",
    },
    "cooked-pasta": {
        "name": "Pâtes cuites",
        "question": "Combien de temps se gardent les pâtes cuites ?",
        "description": "Les pâtes cuites se gardent 3 à 4 jours au réfrigérateur et 1 à 2 mois au congélateur. Des pâtes moisies vont "
                       "à la poubelle. Voici comment les garder sans qu’elles collent.",
        "notes": {
            "fridge": "Nature ou avec sauce.",
            "counter": "Seulement 1 heure si la pièce dépasse {temp:90}.",
        },
        "why": "Les pâtes cuites sont molles, humides et riches en amidon, ce qui plaît aux microbes et aux moisissures. "
               "L’application USDA FoodKeeper autorise jusqu’à 5 jours, mais nous suivons la règle plus prudente des 3 à 4 jours pour tous les restes.",
        "spoiled_signs": [
            "Des pâtes gluantes, ou une pellicule qui ne part pas au rinçage.",
            "Une odeur aigre ou de moisi.",
            "De la moisissure, même un peu. L’USDA indique que des pâtes cuites moisies doivent être jetées, pas triées.",
            "Des bouts secs et durs sont simplement desséchés. Ils sont sans risque, mais vous pouvez les couper.",
        ],
        "how_to_store": [
            "Laissez-les tiédir quelques minutes, puis mettez-les dans une boîte peu profonde et fermée dans les 2 heures.",
            "Mélangez les pâtes nature avec un peu d’huile pour qu’elles ne forment pas un bloc.",
            "Rangez les pâtes et la sauce ensemble ou séparément ; les deux se gardent 3 à 4 jours.",
            "Réchauffez-les avec un peu d’eau à la poêle ou au micro-ondes jusqu’à ce qu’elles soient bien chaudes et fumantes.",
        ],
        "common_mistake": "Cuire tout un paquet de pâtes le dimanche pour la semaine. Le vendredi, elles ont dépassé leur durée sûre. "
                          "Cuisez de quoi tenir 3 jours, et congelez le surplus tout de suite au lieu de le laisser au réfrigérateur "
                          "jusqu’à ce qu’il soit trop tard.",
        "freezing": "Les pâtes cuites se congèlent 1 à 2 mois. Faites-les cuire une minute de moins que d’habitude pour qu’elles ne "
                    "deviennent pas molles, laissez-les refroidir, mélangez-les avec un peu d’huile et congelez-les en portions. "
                    "Les plats de pâtes au four comme les lasagnes se congèlent mieux que les pâtes nature. Réchauffez-les directement "
                    "congelées dans la sauce ou dans l’eau bouillante.",
    },
    "eggs": {
        "name": "Œufs",
        "question": "Combien de temps se gardent les œufs ?",
        "description": "Les œufs crus dans leur coquille se gardent 3 à 5 semaines au réfrigérateur. Ne les congelez pas dans leur "
                       "coquille. Voici comment les conserver et les vérifier.",
        "notes": {
            "fridge": "À compter du jour où vous les rapportez à la maison. Gardez-les à {temp:40} ou moins.",
            "counter": "Pour des œufs qui étaient déjà au froid dans le magasin.",
        },
        "why": "Aux États-Unis, les œufs vendus sont lavés, ce qui enlève une fine couche naturelle sur la coquille. "
               "Sans elle, les microbes entrent plus facilement : des œufs froids doivent donc rester au froid.",
        "spoiled_signs": [
            "Cassez-le d’abord dans un bol. Un œuf gâté sent fortement le soufre, comme le chou pourri.",
            "Le blanc est rose, vert ou a un reflet étrange. Jetez-le.",
            "La coquille est fêlée ou gluante. N’utilisez pas les œufs fêlés de la boîte.",
            "Le test de l’eau (l’œuf qui flotte) dit seulement qu’un œuf est vieux, car l’air s’accumule à l’intérieur avec le temps. "
            "Un vieil œuf peut être sûr et un œuf frais peut être gâté : fiez-vous à votre nez.",
        ],
        "how_to_store": [
            "Gardez-les dans leur boîte d’origine. Elle les empêche d’absorber les odeurs et de se dessécher.",
            "Posez la boîte sur une étagère du milieu, pas dans la porte. La porte se réchauffe chaque fois que vous ouvrez le réfrigérateur.",
            "Ne lavez pas les œufs à la maison. L’eau peut faire passer les microbes à travers la coquille.",
            "Vous avez acheté des œufs qui n’étaient pas au froid dans le magasin, comme certains œufs de ferme ? "
            "Demandez au producteur comment ils ont été conservés.",
        ],
        "common_mistake": "Laisser une boîte d’œufs sur le plan de travail après les courses ou la pâtisserie. Un œuf froid qui se "
                          "réchauffe se couvre d’humidité, un peu comme un verre froid en été. Cette eau aide les microbes à traverser "
                          "la coquille. Après 2 heures hors du réfrigérateur, le plus sûr est de les jeter.",
        "freezing": "Ne congelez pas les œufs dans leur coquille : l’intérieur gonfle et la coquille éclate. Vous pouvez les casser, "
                    "battre les jaunes et les blancs ensemble, et les congeler dans une boîte hermétique jusqu’à 12 mois. Les blancs "
                    "crus seuls se congèlent bien aussi. Décongelez-les au réfrigérateur et faites-les bien cuire.",
    },
    "hard-boiled-eggs": {
        "name": "Œufs durs",
        "question": "Combien de temps se gardent les œufs durs ?",
        "description": "Les œufs durs se gardent 1 semaine au réfrigérateur, écalés ou non. Ne les congelez pas. "
                       "Voici comment les garder et repérer un œuf gâté.",
        "notes": {
            "fridge": "Écalés ou dans leur coquille.",
            "counter": "Seulement 1 heure si la pièce dépasse {temp:90}.",
        },
        "why": "La cuisson enlève la fine couche extérieure de l’œuf. Un œuf cuit se gâte donc plus vite qu’un œuf cru : "
               "il doit aller au réfrigérateur peu après avoir refroidi.",
        "spoiled_signs": [
            "Une forte odeur de soufre quand vous l’écalez. Une légère odeur est normale, une forte ne l’est pas.",
            "Le blanc est visqueux ou farineux.",
            "Vous voyez des taches sombres ou duveteuses.",
            "Un anneau vert ou gris autour du jaune n’est pas grave. Il vient d’une cuisson trop longue, pas des microbes.",
        ],
        "how_to_store": [
            "Refroidissez-les dans l’eau froide, puis mettez-les au réfrigérateur dans les 2 heures.",
            "Les œufs non écalés se gardent mieux. La coquille protège l’œuf.",
            "Les œufs écalés vont dans une boîte fermée. Un essuie-tout humide posé dessus les empêche de sécher.",
            "Notez le jour de la cuisson sur la boîte, ou au crayon sur les coquilles.",
        ],
        "common_mistake": "Laisser des œufs dehors pendant des heures, pour une chasse aux œufs ou un pique-nique, puis les remettre "
                          "au réfrigérateur. Le temps passé hors du froid s’additionne. Si des œufs ont été cachés dehors ou sont "
                          "restés à l’air plus de 2 heures, gardez-les pour la décoration et ne les mangez pas.",
        "freezing": "Ne congelez pas les œufs durs entiers : les blancs deviennent caoutchouteux et aqueux. Vous pouvez congeler "
                    "seulement les jaunes cuits pendant quelques mois, pour les émietter sur des salades plus tard. Si vous avez "
                    "trop d’œufs, faites plutôt une salade aux œufs et mangez-la dans les 3 à 4 jours.",
    },
}
