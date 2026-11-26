"""Français : poisson et fruits de mer, sauces et condiments."""

TR = {
    "salmon": {
        "name": "Saumon",
        "question": "Combien de temps se garde le saumon cru ?",
        "description": "Le saumon cru se garde 1 à 2 jours au réfrigérateur et 2 à 3 mois au congélateur. "
                       "Voici comment conserver le saumon frais et savoir s’il est gâté.",
        "notes": {"fridge": "Cru. Le saumon cuit se garde 3 à 4 jours."},
        "why": "Le saumon est un poisson gras. Sa graisse s’altère vite, et les microbes du poisson cru se multiplient même "
               "dans un réfrigérateur froid. Le saumon frais a donc l’une des durées au réfrigérateur les plus courtes de votre cuisine.",
        "spoiled_signs": [
            "Une odeur forte, aigre ou d’ammoniaque. Le saumon frais sent peu, comme l’eau de mer propre.",
            "La chair est terne ou grise au lieu d’être d’un rose ou orange vif.",
            "Il est visqueux, ou garde la marque quand vous appuyez dessus.",
            "Un dépôt laiteux sur la surface, ou des bords bruns et secs.",
        ],
        "how_to_store": [
            "Gardez-le dans son emballage ou une boîte hermétique sur l’étagère du bas, la partie la plus froide de la plupart des réfrigérateurs.",
            "Posez la boîte dans un plat pour que le jus de poisson ne coule pas sur les autres aliments.",
            "Cuisez-le ou congelez-le dans les 2 jours après l’achat, même si la date sur l’emballage est plus lointaine.",
            "Faites-le cuire à {temp:145}, ou jusqu’à ce que la chair se détache facilement à la fourchette.",
        ],
        "common_mistake": "Décongeler du saumon sur le plan de travail ou dans l’eau tiède. Les bords fins se réchauffent et "
                          "commencent à se gâter alors que le centre épais est encore congelé. Décongelez-le une nuit au "
                          "réfrigérateur. Si vous êtes pressé, mettez-le dans un sac fermé et plongez-le dans l’eau froide, "
                          "en changeant l’eau toutes les 30 minutes.",
        "freezing": "Le saumon se congèle bien pendant 2 à 3 mois. Emballez chaque filet bien serré, puis mettez-le dans un sac "
                    "de congélation sans air. Un poisson gras se dessèche et prend un goût fort s’il reste congelé beaucoup plus "
                    "longtemps : notez la date sur le sac. Vous pouvez le cuire directement congelé ; ajoutez simplement quelques minutes.",
    },
    "cooked-shrimp": {
        "name": "Crevettes cuites",
        "question": "Combien de temps se gardent les crevettes cuites ?",
        "description": "Les crevettes cuites se gardent 3 à 4 jours au réfrigérateur et 1 à 3 mois au congélateur. "
                       "Les crevettes crues ne se gardent que 1 à 3 jours. Voici comment les garder sans risque.",
        "notes": {
            "fridge": "Cuites. Crevettes crues : 1 à 3 jours.",
            "counter": "Seulement 1 heure si la pièce dépasse {temp:90}.",
        },
        "why": "Les fruits de mer se gâtent vite dès qu’ils se réchauffent, et un plateau de crevettes reste dehors des heures "
               "pendant une fête. Les crevettes cuites sont sûres quelques jours au réfrigérateur, mais seulement si elles restent au froid.",
        "spoiled_signs": [
            "Une odeur aigre, de poisson fort ou d’ammoniaque. De bonnes crevettes cuites ne sentent presque rien.",
            "Une couche visqueuse qui reste après rinçage.",
            "Des taches grises ou jaunes sur la chair rose et blanche.",
            "Une bouchée molle. Des crevettes cuites fraîches sont fermes et élastiques.",
        ],
        "how_to_store": [
            "Mettez les restes de crevettes dans une boîte hermétique peu profonde et au réfrigérateur dans les 2 heures.",
            "Pendant une fête, posez le plateau de crevettes sur un bol de glace et remplacez-le au bout de 2 heures.",
            "Rangez les crevettes crues et cuites dans des boîtes séparées pour que le jus cru ne touche jamais les crevettes cuites.",
            "Quand vous cuisez des crevettes crues, faites-les cuire jusqu’à ce qu’elles soient nacrées et opaques à cœur.",
        ],
        "common_mistake": "Acheter une couronne de crevettes cuites surgelées, la décongeler sur le plan de travail, puis la "
                          "laisser dehors toute la fête. Décongelez-la au réfrigérateur la veille. Sortez-en la moitié, gardez "
                          "le reste au froid, et remplissez le plat au lieu de laisser un grand plateau dehors.",
        "freezing": "Les crevettes cuites se congèlent 1 à 3 mois. Décortiquez-les, séchez-les avec un essuie-tout et congelez-les "
                    "à plat dans un sac pour qu’elles ne collent pas entre elles. Elles deviennent un peu caoutchouteuses une fois "
                    "décongelées : elles conviennent surtout aux plats chauds comme les pâtes, le riz sauté et la soupe.",
    },
    "ketchup": {
        "name": "Ketchup",
        "question": "Combien de temps se garde le ketchup ?",
        "description": "Le ketchup ouvert se garde 6 mois au réfrigérateur, et le ketchup du commerce ne risque rien non plus dans "
                       "le placard. Une bouteille fermée se garde environ un an.",
        "notes": {
            "fridge": "Après ouverture. C’est pour le meilleur goût.",
            "pantry": "Bouteille fermée.",
        },
        "why": "Le ketchup du commerce est plein de vinaigre, de sucre et de sel : les microbes ont du mal à s’y développer. "
               "L’étiquette dit de le mettre au réfrigérateur après ouverture pour garder son goût et sa couleur, pas pour la sécurité.",
        "spoiled_signs": [
            "De la moisissure sur le bouchon ou dans le goulot. Jetez la bouteille.",
            "Il sent l’aigre ou la levure, ou il pétille quand vous l’ouvrez.",
            "Une couche d’eau sur le dessus, c’est normal. Secouez simplement la bouteille.",
            "Une couleur brun foncé et un goût fade signalent un vieux ketchup. Il est sans risque mais pas bon.",
        ],
        "how_to_store": [
            "Gardez le ketchup ouvert au réfrigérateur si vous l’utilisez lentement. Il reste vif et frais 6 mois.",
            "Une bouteille sur la table, comme au snack, ne pose pas de problème si vous la finissez en quelques semaines.",
            "Essuyez le bouchon et le bec de temps en temps. C’est sur le ketchup séché à cet endroit que la moisissure commence.",
            "Le ketchup maison n’a pas de conservateurs : gardez-le toujours au réfrigérateur et préparez-en de petites quantités.",
        ],
        "common_mistake": "Compléter une bouteille à moitié vide avec une nouvelle. Le vieux ketchup du fond n’est jamais utilisé, "
                          "et le mélange se gâte plus tôt que chaque bouteille ne l’aurait fait seule. Finissez une bouteille avant "
                          "d’ouvrir la suivante.",
        "freezing": "Vous pouvez congeler le ketchup, mais c’est rarement utile. Si vous en avez fait une grande quantité à la maison, "
                    "congelez-le dans un bac à glaçons, puis mettez les cubes dans un sac. Utilisez-les dans les sauces et les "
                    "ragoûts dans les quelques mois. La texture devient plus liquide après décongélation.",
    },
    "mayonnaise": {
        "name": "Mayonnaise",
        "question": "Combien de temps se garde la mayonnaise ?",
        "description": "La mayonnaise ouverte se garde 2 mois au réfrigérateur. Les plats à la mayonnaise, comme la salade de pommes "
                       "de terre, ne doivent pas rester plus de 2 heures hors du frigo.",
        "notes": {
            "fridge": "Après ouverture.",
            "pantry": "Bocal fermé seulement.",
        },
        "why": "La mayonnaise en bocal est faite avec des œufs pasteurisés et de l’acide, ce qui la rend stable. "
               "Le risque vient de ce avec quoi on la mélange : poulet, œufs, pâtes et pommes de terre se gâtent vite.",
        "spoiled_signs": [
            "Elle sent l’aigre, le vieux vinaigre, ou simplement pas normal.",
            "La couleur vire au jaune brunâtre ou au gris.",
            "L’huile s’est séparée en couche et ne se remélange plus.",
            "Vous voyez de la moisissure. Jetez tout le bocal, pas seulement le dessus.",
        ],
        "how_to_store": [
            "Remettez le bocal au réfrigérateur juste après l’avoir utilisé.",
            "Prenez un couteau ou une cuillère propre à chaque fois. Les miettes et les restes de nourriture apportent des microbes dans le bocal.",
            "Fermez bien le couvercle et notez dessus la date d’ouverture.",
            "Les flacons souples suivent les mêmes règles que les bocaux : au réfrigérateur une fois ouverts, et à utiliser dans les 2 mois.",
            "La mayonnaise maison est faite avec un œuf cru. Gardez-la au froid, faites-en de petites quantités et traitez-la comme un œuf frais.",
        ],
        "common_mistake": "Accuser la mayonnaise quand une salade de pommes de terre ou de poulet rend les gens malades. La cause "
                          "habituelle, c’est la salade restée dehors pendant un pique-nique. Les salades à la mayonnaise se gardent "
                          "3 à 4 jours au réfrigérateur, et seulement 2 heures hors du frigo, ou 1 heure quand il fait plus de {temp:90}.",
        "freezing": "Ne congelez pas la mayonnaise. L’huile et l’œuf se séparent à la décongélation, et elle devient granuleuse et "
                    "huileuse. Les salades à la mayonnaise se congèlent mal aussi. N’en préparez que ce que vous pouvez manger en 3 à 4 jours.",
    },
}
