"""Français : viande et volaille."""

TR = {
    "raw-chicken": {
        "name": "Poulet cru",
        "question": "Combien de temps se garde le poulet cru ?",
        "description": "Le poulet cru ne se garde que 1 à 2 jours au réfrigérateur et jusqu’à 9 mois au congélateur. "
                       "Ne le décongelez jamais à température ambiante. Voici comment le manipuler.",
        "notes": {
            "fridge": "En morceaux ou entier. Gardez-le à {temp:40} ou moins.",
            "freezer": "En morceaux. Un poulet entier garde sa qualité jusqu’à 1 an.",
        },
        "why": "Le poulet cru porte souvent des microbes comme la salmonelle. Le froid les ralentit mais ne les arrête pas : "
               "le poulet cru a l’une des durées au réfrigérateur les plus courtes de tous les aliments.",
        "spoiled_signs": [
            "Il sent l’aigre ou l’œuf. Un poulet frais n’a presque pas d’odeur.",
            "Il est collant ou visqueux, même après vous être rincé les doigts.",
            "La viande est grise ou verte au lieu d’être rose.",
            "L’emballage est gonflé d’air.",
        ],
        "how_to_store": [
            "Mettez-le au réfrigérateur ou au congélateur dès votre retour à la maison.",
            "Rangez-le sur l’étagère du bas, dans un plat ou un sac, pour que le jus ne coule pas sur les autres aliments.",
            "Cuisez-le ou congelez-le dans les 2 jours, même si la date sur l’emballage est plus lointaine.",
            "Décongelez-le au réfrigérateur, dans de l’eau froide changée toutes les 30 minutes, ou au micro-ondes.",
        ],
        "common_mistake": "Décongeler du poulet sur le plan de travail toute la journée. L’extérieur se réchauffe bien avant que "
                          "le centre ne dégèle, et les microbes se multiplient sur cette surface tiède. Décongelez-le plutôt une "
                          "nuit au réfrigérateur. Une barquette de morceaux demande en général environ une journée.",
        "freezing": "Le poulet cru se congèle très bien. Emballez-le bien serré ou utilisez des sacs de congélation sans air, "
                    "et notez la date. Les morceaux gardent leur meilleure qualité environ 9 mois, et un poulet entier environ "
                    "un an. Il reste sûr tant qu’il reste congelé, mais il peut se dessécher au-delà.",
    },
    "ground-beef": {
        "name": "Bœuf haché",
        "question": "Combien de temps se garde le bœuf haché ?",
        "description": "Le bœuf haché cru se garde 1 à 2 jours au réfrigérateur et 3 à 4 mois au congélateur. "
                       "Voici comment savoir s’il est gâté.",
        "notes": {"fridge": "Cru. Le bœuf haché cuit se garde 3 à 4 jours."},
        "why": "Hacher la viande répand les microbes de sa surface dans toute la masse. "
               "C’est pour cela que la viande hachée se gâte bien plus vite qu’un steak entier.",
        "spoiled_signs": [
            "Il sent l’aigre ou le pourri. Le bœuf frais a une odeur douce de viande.",
            "Il est visqueux ou collant.",
            "Toute la barquette est devenue grise ou brune, dedans comme dehors.",
            "Un centre gris avec un extérieur rouge, c’est normal. Le milieu n’a simplement pas reçu d’air : ce n’est pas un signe d’altération.",
        ],
        "how_to_store": [
            "Mettez-le au réfrigérateur dans les 2 heures qui suivent l’achat, ou 1 heure par forte chaleur.",
            "Rangez-le sur l’étagère la plus basse dans un plat ou un sac, loin des aliments que vous mangez crus.",
            "Cuisez-le ou congelez-le dans les 2 jours.",
            "Faites-le cuire jusqu’à ce que le centre atteigne {temp:160}. La couleur seule ne dit pas s’il est cuit.",
            "Une fois cuit, en sauce bolognaise ou en farce par exemple, il se garde 3 à 4 jours au réfrigérateur, comme les autres restes.",
        ],
        "common_mistake": "Se fier à la couleur. On jette souvent du bon bœuf parce que le centre est gris, et on garde du bœuf "
                          "gâté parce que l’extérieur est encore rouge. Fiez-vous plutôt à la date d’achat, à l’odeur et au toucher.",
        "freezing": "Aplatissez le bœuf haché cru dans un sac de congélation avant de le congeler. Il congèle et décongèle vite, "
                    "et s’empile bien. Utilisez-le dans les 3 à 4 mois pour le meilleur goût. Décongelez-le au réfrigérateur, "
                    "et cuisez-le dans les 1 à 2 jours après décongélation.",
    },
    "deli-meat": {
        "name": "Charcuterie en tranches",
        "question": "Combien de temps se garde la charcuterie en tranches ?",
        "description": "La charcuterie entamée ou tranchée au rayon traiteur se garde 3 à 5 jours au réfrigérateur et 1 à 2 mois "
                       "au congélateur. Voici pourquoi le compte à rebours démarre à l’ouverture.",
        "notes": {
            "fridge": "Une fois ouverte, ou tranchée au rayon traiteur. Paquets fermés : jusqu’à 2 semaines.",
            "counter": "Seulement 1 heure si la pièce dépasse {temp:90}.",
        },
        "why": "La charcuterie peut porter la listeria, un microbe qui continue à se multiplier lentement même dans un "
               "réfrigérateur froid. C’est pourquoi elle se garde peu de temps une fois le paquet ouvert.",
        "spoiled_signs": [
            "Elle est visqueuse ou laisse un film sur les doigts.",
            "Elle sent l’aigre ou une odeur bizarre.",
            "Les bords sont brillants, ternes ou d’une autre couleur.",
            "La listeria ne change ni l’aspect ni l’odeur : respectez la limite de 3 à 5 jours même si elle semble bonne.",
        ],
        "how_to_store": [
            "Notez sur le paquet le jour où vous l’avez ouvert.",
            "Un paquet fermé du magasin se garde jusqu’à 2 semaines au réfrigérateur. Les 3 à 5 jours commencent à l’ouverture.",
            "Refermez bien le paquet, ou mettez les tranches dans un sac ou une boîte hermétique.",
            "Rangez-la dans la partie la plus froide du réfrigérateur, pas dans la porte.",
            "Si vous êtes enceinte, avez plus de 65 ans ou un système immunitaire affaibli, réchauffez la charcuterie jusqu’à "
            "ce qu’elle soit bien chaude et fumante, à {temp:165}.",
        ],
        "common_mistake": "Lire la date sur le paquet après l’avoir ouvert. Cette date vaut pour un paquet fermé. "
                          "Une fois ouvert, vous avez 3 à 5 jours, quoi que dise l’étiquette.",
        "freezing": "Vous pouvez congeler la charcuterie 1 à 2 mois. Elle peut rendre un peu d’eau en décongelant : elle convient "
                    "surtout aux plats chauds comme les croque-monsieur, les omelettes et les pâtes. Congelez-la en petites portions "
                    "avec du papier entre les tranches, pour ne sortir que ce dont vous avez besoin.",
    },
    "bacon": {
        "name": "Bacon",
        "question": "Combien de temps se garde le bacon ?",
        "description": "Le bacon cru se garde 7 jours au réfrigérateur après l’achat, et le bacon cuit 4 à 5 jours. "
                       "Voici comment le conserver et savoir s’il est gâté.",
        "notes": {"fridge": "Bacon cru. Restes de bacon cuit : 4 à 5 jours."},
        "why": "Le bacon est salé et fumé, ce qui ralentit l’altération sans l’arrêter. "
               "Le bacon cru reste du porc cru : il lui faut le réfrigérateur et une cuisson complète.",
        "spoiled_signs": [
            "Une odeur aigre ou de pourri au lieu d’une odeur fumée et salée.",
            "La viande devient grise, verte ou brune, ou le gras jaunit.",
            "Un film visqueux ou collant sur les tranches.",
            "De la moisissure, de n’importe quelle couleur. Jetez tout le paquet.",
        ],
        "how_to_store": [
            "Prenez le bacon en dernier au magasin et mettez-le au réfrigérateur dès votre retour.",
            "Une fois le paquet ouvert, emballez bien le reste ou mettez-le dans un sac hermétique.",
            "Utilisez le bacon cru dans les 7 jours, ou congelez-le.",
            "Laissez refroidir le bacon cuit, enveloppez-le dans un essuie-tout dans une boîte, et mangez-le dans les 4 à 5 jours.",
        ],
        "common_mistake": "Congeler un paquet entier, puis s’acharner sur un bloc gelé pour deux tranches. Roulez chaque tranche, "
                          "ou posez-les à plat sur un plateau avec du papier entre elles, et congelez-les avant de les mettre en sac. "
                          "Vous pourrez ensuite sortir exactement ce qu’il vous faut.",
        "freezing": "Le bacon cru s’utilise de préférence dans un délai de 1 mois après la congélation. Le guide de l’USDA sur le bacon "
                    "accepte jusqu’à 4 mois pour la qualité, mais une viande salée et grasse prend de mauvais goûts au congélateur : "
                    "nous retenons donc la durée plus courte du tableau de conservation de l’USDA. Décongelez-le au réfrigérateur, "
                    "ou faites cuire les tranches fines directement congelées.",
    },
}
