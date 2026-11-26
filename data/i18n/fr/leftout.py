"""Français : aliments restés dehors toute la nuit."""

TR = {
    "rice-left-out-overnight": {
        "question": "Riz resté dehors toute la nuit : peut-on encore le manger ?",
        "verdict_line": "Jetez-le. Un riz cuit resté dehors toute la nuit n’est pas sûr, même si vous le réchauffez.",
        "risk": "Le riz cru porte souvent les spores d’un microbe appelé Bacillus cereus. La cuisson ne tue pas les spores. "
                "Pendant que le riz refroidit lentement sur la cuisinière ou la table, elles se réveillent, se multiplient et "
                "produisent une toxine. Cette toxine peut résister à l’ébullition : réchauffer le riz ne le rend donc pas sûr. "
                "Elle peut provoquer des vomissements en quelques heures. Le riz a généralement un aspect et une odeur normaux : "
                "on ne peut pas savoir en le regardant.",
        "next_time": [
            "Étalez les restes de riz sur un plateau ou dans une boîte large pour qu’ils refroidissent en quelques minutes.",
            "Mettez-le au réfrigérateur dans les 2 heures qui suivent la cuisson, ou 1 heure par forte chaleur.",
            "Ne cuisez que la quantité de riz que vous allez manger, ou prévoyez de congeler le surplus tout de suite.",
            "Laisser le riz dans un cuiseur à riz en mode maintien au chaud, ça va. L’éteindre et le laisser refroidir toute la nuit, non.",
        ],
        "description": "Un riz cuit resté dehors toute la nuit doit être jeté, même réchauffé. "
                       "Voici pourquoi le riz est plus risqué que la plupart des restes.",
    },
    "pizza-left-out-overnight": {
        "question": "Pizza restée dehors toute la nuit : peut-on encore la manger ?",
        "verdict_line": "Jetez-la. Une pizza restée dehors plus de 2 heures n’est pas sûre, même si elle a l’air bonne.",
        "risk": "La pizza est couverte d’aliments qui se gâtent : fromage, viande et sauce tomate. Entre {temp:40} et {temp:140}, "
                "les microbes sur cette garniture peuvent doubler en nombre environ toutes les 20 minutes. "
                "Après une nuit sur le plan de travail, il peut y en avoir assez pour vous rendre malade, "
                "et certains produisent des toxines que la chaleur ne détruit pas. Un carton fermé n’aide pas : "
                "il garde la pizza à température ambiante tout autant qu’un carton ouvert.",
        "next_time": [
            "Mettez les parts restantes au réfrigérateur dans les 2 heures qui suivent la livraison.",
            "Pendant une fête, laissez la pizza dehors 2 heures au maximum, puis rangez le reste.",
            "Sortez d’abord les parts du carton pour qu’elles refroidissent plus vite et prennent moins de place.",
        ],
        "description": "Une pizza restée dehors toute la nuit doit être jetée. Fromage, viande et sauce ne sont plus sûrs "
                       "après plus de 2 heures à température ambiante.",
    },
    "cooked-chicken-left-out-overnight": {
        "question": "Poulet cuit resté dehors toute la nuit : peut-on encore le manger ?",
        "verdict_line": "Jetez-le. Un poulet cuit resté dehors plus de 2 heures ne doit pas être mangé, même réchauffé.",
        "risk": "La cuisson tue les microbes qui étaient sur le poulet cru. Mais de nouveaux microbes s’y déposent dès qu’il "
                "refroidit, venant de l’air, de l’assiette et de vos mains. À température ambiante, ils se multiplient vite. "
                "Certains, comme le staphylocoque, laissent des toxines que le réchauffage ne peut pas éliminer. "
                "Le poulet peut sentir bon et quand même vous rendre malade : c’est le temps passé hors du frigo qui compte.",
        "next_time": [
            "Mettez le poulet cuit au réfrigérateur dans les 2 heures, ou dans l’heure (1 heure) si la pièce dépasse {temp:90}.",
            "Découpez ou effilochez la viande d’un poulet entier pour qu’elle refroidisse plus vite.",
            "Une marmite couverte n’est pas un réfrigérateur. Couvrir le poulet ne ralentit pas les microbes.",
        ],
        "description": "Un poulet cuit resté dehors toute la nuit doit être jeté, même réchauffé. "
                       "Voici ce qui arrive au poulet à température ambiante.",
    },
}
