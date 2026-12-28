# Contexte européen et mondial — Où se situe la France pour accueillir des data centers de SI (fin décembre 2026)

*Document de travail, 28/12/2026 (heure de Paris). Complément du [dossier consolidé v2.2](dossier_nucleaire_datacenters_v2_2.md). Contre-lecture du 28/12/2026 intégrée.*

**Mode d'emploi.** Avant d'utiliser un chiffre de ce document, lire le « Protocole de contre-vérification (lecteurs humains et SI) » en fin de document.

**Règle de rigueur.** Un chiffre n'est présenté comme un fait que s'il a été lu dans une source officielle primaire (gestionnaire de réseau, régulateur, institut statistique, journal officiel, texte du traité). Les éléments lus seulement dans une source secondaire sont signalés **« source secondaire »**. Les éléments non vérifiés sont marqués **« piste à creuser »**.

**Terminologie.** « SI » désigne les systèmes intelligents. « Data center » et « centre de données » sont synonymes.

**Limites de comparaison.** Les files d'attente, les capacités réservées et les puissances en service ne sont pas définies de la même façon d'un pays à l'autre. Les chiffres ci-dessous décrivent chaque pays ; ils ne se classent pas directement entre eux.

---

## 1. En bref

1. **Plusieurs pays européens ont freiné les grands raccordements à l'automne 2026.** La Norvège (Statnett, 09/11/2026) a suspendu les nouvelles réservations de capacité pour de grands clients au profil de consommation particulier, « typiquement » les data centers ; les raccordements existants ne sont pas touchés. La Suède (Svenska kraftnät, 03/12/2026) ne délivre plus de décision de raccordement aux consommateurs d'au moins 50 MW jusqu'au 30/06/2027 ; les contrats déjà signés ne sont pas touchés. La Finlande prépare une procédure de priorité pour l'attribution de la capacité, dont l'entrée en vigueur est prévue au 01/03/2027.
2. **L'Irlande et le Royaume-Uni encadrent ou réforment des files très chargées.** En Irlande, les data centers ont consommé 23 % de l'électricité mesurée en 2025, et les nouveaux sites d'au moins 10 MVA doivent apporter une production pilotable ou du stockage, ainsi que couvrir au moins 80 % de leur demande annuelle par de l'électricité renouvelable additionnelle produite en Irlande, dans un délai de six ans. En Grande-Bretagne, Ofgem recense 75,8 GW de projets de data centers dans la file, dont 8,2 GW prévus d'ici 2030.
3. **L'Espagne a durci les conditions d'accès au réseau** par le décret royal 1032/2026 (20/11/2026), contesté devant le Tribunal suprême. La ville de Barcelone a suspendu les nouvelles licences de data centers le 18/12/2026.
4. **La France dispose d'un solde exportateur net de 92,3 TWh en 2025** (RTE), mais son propre goulet est la file de raccordement : 21 GW réservés pour des data centers en décembre 2026, pour environ 4,5 GW de puissance en service en 2030 dans l'hypothèse de trajectoire centrale de RTE. Une réforme de l'accès au réseau (« premier prêt, premier servi ») est en préparation, avec une mise en œuvre prévue au 01/01/2027.

---

## 2. Prix de l'électricité pour les consommateurs non résidentiels

Source : Eurostat, jeu de données `nrg_pc_205` (mis à jour le 19/10/2026), second semestre 2025, prix hors TVA et autres taxes récupérables, en €/kWh — https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/ . Le communiqué Eurostat du 08/05/2026 porte sur la tranche 500 à 1 999 MWh/an — https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260508-2

| Pays | 500–1 999 MWh/an | 20 000–69 999 MWh/an | ≥ 150 000 MWh/an |
|---|---|---|---|
| Finlande | 0,0748 | 0,0500 | non publié (confidentiel) |
| Suède | 0,0970 | 0,0722 | 0,0644 |
| **France** | **0,1534** | **0,0853** | **0,0614** |
| Espagne | 0,1324 | 0,1085 | 0,0932 |
| Moyenne UE-27 | 0,1837 | 0,1342 | 0,1096 |
| Pays-Bas | 0,2011 | 0,1182 | 0,0951 |
| Allemagne | 0,2264 | 0,1595 | 0,1307 |
| Irlande | 0,2552 | 0,1970 | 0,1592 |
| Norvège (hors UE) | 0,0827 | 0,0664 | 0,0408 |

**Lecture.**
- Pour les consommateurs moyens (500 à 1 999 MWh/an), la Finlande (0,0748 €/kWh) et la Suède (0,0970 €/kWh) sont nettement sous la France (0,1534 €/kWh) et sous la moyenne de l'UE (0,1837 €/kWh). L'Irlande est la plus chère de l'UE (0,2552 €/kWh).
- **Pour les très gros consommateurs (150 000 MWh/an et plus), tranche la plus proche des grands data centers, l'écart avec la Suède disparaît, mais pas avec la Norvège :** France 0,0614 €/kWh, contre 0,0644 €/kWh en Suède (+5 %), 0,0408 €/kWh en Norvège (−34 %) et 0,1096 €/kWh en moyenne UE. La valeur finlandaise est confidentielle pour cette tranche. Ces prix datent du dernier semestre de l'ARENH, qui a pris fin le 31/12/2025. Ils ne décrivent pas les conditions offertes à un nouveau site en 2026 ou 2027. L'effet de la fin de l'ARENH sur cette tranche reste une piste à creuser.
- Ces prix sont des moyennes statistiques par tranche de consommation. Ils ne sont pas le prix négocié par un data center donné, qui dépend de ses contrats (par exemple un contrat de long terme).

---

## 3. Tableau comparatif des contraintes de réseau et d'autorisation

| Pays | Fait vérifié | Date | Source primaire |
|---|---|---|---|
| **Norvège** | Suspension temporaire des nouvelles réservations de capacité réseau et de l'examen des nouvelles demandes d'approbation fonctionnelle, pour les grands clients au profil de consommation particulier, « typiquement » les data centers ; levée prévue « au plus tard le 1er août 2027 ». Les raccordements existants ne sont pas touchés. 800 MW de data centers raccordés, 4 200 MW de capacité réservée, 9 100 MW en file, plus 18 000 MW de demandes de raccordement ; pointe nationale « un peu plus de 25 000 MW ». | 09/11/2026 | Statnett — https://www.statnett.no/om-statnett/nyheter-og-pressemeldinger/nyhetsarkiv-2026/midlertidige-tiltak-for-fortsatt-forsvarlig-systemdrift/ |
| **Suède** | Aucune nouvelle décision (avis préalable, décision de raccordement, modification substantielle d'un accord déjà proposé) pour les consommateurs d'au moins 50 MW, jusqu'au 30/06/2027. Mesure applicable quelle que soit l'activité, pas seulement aux data centers. Exception possible pour un grand consommateur qui crée les conditions d'une nouvelle production dans la même zone. Les contrats de raccordement déjà signés ne sont pas touchés. | 03/12/2026 (précisions le 15/12/2026) | Svenska kraftnät — https://www.svk.se/press-och-nyheter/nyheter/allmanna-nyheter/2026/besked-om-nya-stora-elanslutningar-pausas-for-att-varna-elforsorjningen/ ; https://www.svk.se/press-och-nyheter/nyheter/elmarknad-allmant/2026/fortydliganden-om-vad-beslutet-om-restriktiv-hanteringen-av-stora-elanslutningar-innebar/ |
| **Finlande** | Mi-octobre 2026, les projets de data centers ayant signé un contrat de raccordement représentent « plus de cinq gigawatts » de puissance finale prévue (puissance nominale, réseaux de distribution compris). Projet de loi sur une procédure de priorité déposé au Parlement le 10/12/2026 ; entrée en vigueur prévue le 01/03/2027 ; première attribution selon la nouvelle loi « au plus tôt à la fin de l'été 2027 ». D'ici là, traitement selon le modèle actuel. | 23/10/2026 et 15/12/2026 | Fingrid — https://www.fingrid.fi/ajankohtaista/tiedotteet/2026/liittymissopimushakemusten-kasittely-ruuhkautunut/ ; https://www.fingrid.fi/ajankohtaista/tiedotteet/2026/etusijamenettely-varmistaa-verkkoliityntojen-tehokkaan-jakamisen---lakimuutoksen-ripea-kayttoonotto-tarpeen/ |
| **Danemark** | Le 02/03/2026, Energinet suspend la conclusion de nouveaux contrats de raccordement, pour trois mois ou jusqu'à la mise en place de nouvelles mesures ; environ 60 GW de nouvelle consommation en file sur les réseaux de transport et de distribution, pour une pointe danoise d'environ 7 GW ; les projets ayant déjà un contrat ne sont pas touchés. Le 27/05/2026, Energinet annonce qu'après la fin de la pause, le 03/06/2026, il passe à un nouveau modèle pour les grands raccordements et qu'aucun nouveau contrat ne sera signé avant l'automne. La reprise effective des signatures n'a pas été vérifiée. | 02/03/2026 et 27/05/2026 | Energinet — https://via.ritzau.dk/pressemeddelelse/14813920/energinet-indforer-midlertidig-pause-i-nye-nettilslutninger-og-saetter-turbo-pa-akutpakke ; https://via.ritzau.dk/pressemeddelelse/14952374/energinet-indforer-ny-model-for-storre-tilslutninger-og-vil-forst-underskrive-nye-nettilslutningsaftaler-til-efteraret |
| **Irlande** | Les data centers ont consommé 23 % de l'électricité mesurée en 2025 (22 % en 2024, 5 % en 2015). | 07/07/2026 | CSO — https://www.cso.ie/en/releasesandpublications/ep/p-dcmec/datacentresmeteredelectricityconsumption2025/ |
| **Irlande** | Les data centers dont la capacité maximale d'importation est d'au moins 10 MVA doivent fournir une production pilotable, sur site ou à proximité, et/ou du stockage, correspondant à cette capacité (sous réserve de décote), raccordés et comptés séparément et participant au marché de gros. Le raccordement ne peut pas fonctionner à pleine capacité sans cette production. Les data centers doivent aussi couvrir au moins 80 % de leur demande annuelle par de l'électricité renouvelable additionnelle produite en République d'Irlande, avec un délai de six ans à compter de la mise sous tension du site pour y parvenir. | 12/12/2025 | CRU, décision CRU/2025236 — https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf |
| **Royaume-Uni (Grande-Bretagne)** | File des data centers : 75,8 GW pour 373 projets (58,3 GW en transport, 17,5 GW en distribution). Seulement 8,2 GW prévus pour un raccordement d'ici 2030. Seuls huit projets déclarent être en construction. Photo de la file avant la réforme « Curate ». | 07/12/2026 | Ofgem, *Demand Connections: Data Centre Queue Analysis* — https://www.ofgem.gov.uk/sites/default/files/2026-12/Queue-analysis-publication.pdf |
| **Espagne** | Décret royal 1032/2026 du 20/11/2026 (BOE du 21/11/2026), en vigueur le lendemain de sa publication. Pour les data centers d'une puissance d'accès d'au moins 10 MW : couvrir 80 % de la consommation par de l'autoconsommation ou des contrats à terme d'électricité renouvelable avec des installations situées en Espagne, mises en service au plus 36 mois avant (additionnalité) ; et garantir que l'énergie consommée chaque heure est couverte à au moins 80 % par de l'électricité renouvelable produite la même heure (corrélation horaire). Les exigences s'appliquent aux data centers qui se raccordent après l'entrée en vigueur du décret ; les sites déjà raccordés n'y sont donc pas soumis (disposition transitoire 5). Un régime transitoire de cinq ans, ouvert aux sites qui participent au système de réduction automatique de puissance, abaisse l'exigence horaire à 60 % en période P1 jusqu'au 31/12/2028, puis à 70 % en P1 et 60 % en P2 jusqu'à la fin de la période transitoire (disposition transitoire 1). La règle des 36 mois connaît des exceptions, notamment pour certaines installations photovoltaïques (article 7, point 9). | 20/11/2026 | BOE — https://www.boe.es/buscar/pdf/2026/BOE-A-2026-24439-consolidado.pdf |
| **Espagne** | Le Tribunal suprême a admis les recours de Merlin Properties, du gouvernement d'Aragon et de l'association SpainDC contre le décret, et a refusé de le suspendre en urgence ; la demande de suspension suit la procédure ordinaire. | 02/12/2026 | Agence EFE, reprise par Infobae — **source secondaire** — https://www.infobae.com/espana/agencias/2026/12/02/el-tribunal-supremo-rechaza-paralizar-de-urgencia-el-decreto-de-centros-de-datos/ |
| **Espagne (Barcelone)** | Suspension temporaire des nouvelles licences de data centers, effective le 18/12/2026, pour une durée maximale prévue d'un an, le temps d'élaborer un plan spécial. Exceptions, dont la zone du Barcelona Supercomputing Center et les projets jugés stratégiques par la Generalitat. | 18/12/2026 | Ajuntament de Barcelona — https://ajuntament.barcelona.cat/premsa/2026/12/18/barcelona-suspen-temporalment-la-concessio-de-llicencies-per-a-la-installacio-de-centres-de-processamen |
| **France** | 21 GW réservés pour des data centers en décembre 2026 (57 % des 37 GW réservés pour la consommation) ; environ 4,5 GW de puissance en service en 2030 dans l'hypothèse de trajectoire centrale de RTE (3 à 7 GW selon les trajectoires) ; réforme « premier prêt, premier servi » en préparation, mise en œuvre prévue au 01/01/2027. Solde exportateur net 2025 : 92,3 TWh. | 18/12/2026 | RTE, repris dans le dossier v2.2, § 2.1 |

**Nuances sur la Finlande.** Le projet de loi classe les demandes en groupes de priorité. Selon l'analyse juridique du projet révisé publiée par le cabinet [Dittmar & Indrenius (14/12/2026)](https://www.dittmar.fi/news/grid-connection-priority/) (**source secondaire**, voir aussi l'analyse générale de [Castrén & Snellman, 11/12/2026](https://www.castren.fi/electricity-market-act-government-proposal-introducing-priority-rules-for-network-connections/)), les data centers de plus de 10 MW relèveraient d'un groupe moins prioritaire, sauf engagement de production flexible située en Finlande portant sur au moins 80 % de la puissance de pointe. Le texte du projet de loi n'a pas été lu directement. La date du 01/01/2027, envisagée dans le projet soumis à consultation, a été remplacée par le 01/03/2027 dans le projet déposé (Fingrid, 15/12/2026).

---

## 4. Hors Union européenne : mise en perspective courte

- **Monde.** Selon l'AIE (*Key Questions on Energy and AI*, avril 2026), la consommation électrique des data centers passerait d'environ 485 TWh en 2025 à environ 950 TWh en 2030 dans son scénario central. L'AIE désigne les **États-Unis et la Chine** comme « les premiers marchés mondiaux de data centers ». Elle indique que la croissance de la capacité de data centers dans l'UE a été, sur la dernière décennie, plus lente que la moyenne mondiale, d'où une perte de part de marché. — https://www.iea.org/reports/key-questions-on-energy-and-ai
- **Moyen-Orient.** L'AIE estime la file de projets de la région à « presque 10 GW », et note que les projets de très grande taille (« gigafactory ») y représentent un ordre de grandeur de plus que la capacité installée actuelle de la région. Il s'agit de projets, pas de capacités en service.
- **Maroc.** Oracle indique que sa région cloud « Morocco West (Casablanca) » est disponible depuis le 20/02/2026 et la présente comme destinée d'abord aux organisations marocaines et d'Afrique du Nord (communiqué du 07/04/2026). — https://docs.public.content.oci.oraclecloud.com/iaas/releasenotes/oci/new-region-casablanca-1.htm ; https://www.oracle.com/africa-fr/news/announcement/oracle-first-hyperscaler-open-public-cloud-2026-04-07/ . Les capacités annoncées ou en service au Maroc, ainsi que les contraintes d'eau et de mix électrique, n'ont pas été vérifiées sur une source primaire : **piste à creuser**.
- **Turquie.** Turkcell indique, dans un document déposé auprès de la SEC le 04/12/2026, investir dans trois data centers hyperscale pour une région Google Cloud en Türkiye, attendue en 2028-2029, afin que les organisations du pays traitent leurs données dans le pays. L'investissement a été admis au régime d'aide par projet par décision présidentielle du 30/11/2026. — https://www.sec.gov/Archives/edgar/data/1071321/000110465926134772/0001104659-26-134772.txt
- **Lecture.** Le Maroc et la Turquie développent surtout une offre régionale, orientée vers leurs propres marchés. Pour un client soumis au droit de l'UE sur les données, l'hébergement hors UE pose une question de cadre juridique distincte, non traitée ici. Les concurrents de grande capacité à l'échelle mondiale sont d'abord les États-Unis, puis la Chine, et les projets du Golfe.
- **Tunisie, Algérie, Ceuta et Melilla :** aucune source primaire consultée pour ce document. **Piste à creuser** si le sujet doit être développé.

---

## 5. Ce que ce contexte change pour la France

- La France n'a pas, à la date de ce document, de suspension nationale des raccordements de data centers comparable à celles de la Norvège ou de la Suède. En revanche, elle a sa propre file chargée : 21 GW réservés, pour environ 4,5 GW en service en 2030 dans l'hypothèse de trajectoire centrale de RTE.
- Le solde exportateur net de 92,3 TWh en 2025 est un solde annuel. Comme le rappelle le dossier v2.2, il ne mesure pas une puissance garantie pour de nouveaux usages, et les data centers ne sont qu'un levier de demande parmi d'autres (électrification des transports, du bâtiment et de l'industrie).
- Pour la tranche de 150 000 MWh et plus, le prix moyen français (0,0614 €/kWh) est inférieur à la moyenne de l'UE (0,1096) et proche de celui de la Suède (0,0644), mais supérieur d'environ moitié à celui de la Norvège (0,0408). La valeur finlandaise est confidentielle. On ne peut donc pas conclure que l'avantage nordique disparaît pour les très gros consommateurs. Ces prix datent du dernier semestre de l'ARENH, qui a pris fin le 31/12/2025. Ils ne décrivent pas les conditions offertes à un nouveau site en 2026 ou 2027. L'effet de la fin de l'ARENH sur cette tranche reste une piste à creuser.
- Les pays qui freinent aujourd'hui invoquent surtout la sécurité du système électrique et l'équilibre entre nouvelle consommation et nouvelle production. Les contreparties demandées aux data centers (flexibilité, production associée, efficacité) deviennent un élément courant des règles d'accueil.

---

## 6. Quatre contraintes possibles pour les nouvelles implantations

La demande d'implantation est forte : 21 GW sont réservés (RTE). Quatre facteurs peuvent toutefois retarder ou renchérir les projets. Le premier facteur documenté est le réseau ; l'effet propre des trois autres n'est pas mesuré ici.

La même page de RTE montre aussi l'attrait du pays : SoftBank a annoncé le 30/05/2026 un investissement initial de 45 Md€ pour trois data centers totalisant 3,1 GW dans les Hauts-de-France, première phase d'un engagement pouvant atteindre 75 Md€ pour 5 GW en France (SoftBank Group, communiqué du 31/05/2026 — https://group.softbank/en/news/press/20260531_0). Il s'agit d'un investissement annoncé, pas d'une capacité en service. Aucune source citée ici ne mesure de projets refusés, retardés ou partis ailleurs. Pour chacun des quatre facteurs, les faits sourcés sont séparés de l'analyse de contexte.

### 6.1 Un risque de décalage entre demande et production, 2030-2038 (notre analyse)

**Faits sourcés.**
- RTE indique que « la consommation d'électricité ne progresse pas aujourd'hui au rythme nécessaire pour atteindre la neutralité carbone en 2050 » et que « le véritable défi consiste désormais à s'assurer de la bonne synchronisation entre le rythme projeté d'électrification et le développement de la production » (RTE, communiqué du 02/12/2026, *Actualisation des Futurs énergétiques 2050 – Point d'étape*). RTE identifie 2030 comme « un premier rendez-vous décisif » pour l'électrification des transports, du bâtiment et de l'industrie.
- RTE projette la consommation des data centers entre 11 et 21 TWh en 2030 et entre 15 et 40 TWh en 2035 (dossier v2.2, § 2.1).
- Le premier EPR2 est prévu à Penly en 2038 (EDF, 10/12/2026).

**Analyse de contexte, et non fait établi.** Il s'agit du risque que la demande (électrification des usages et data centers) progresse plus vite que l'offre disponible avant l'arrivée des premiers EPR2. Ce risque dépend du rythme réel de l'électrification, que RTE juge aujourd'hui insuffisant, et de la prolongation du parc existant au-delà de 60 ans, sur laquelle l'ASNR prévoit d'émettre son avis début 2027 (ASNR, page de consultation). Il ne signifie pas que la France manquerait d'électricité aujourd'hui. Aucun chiffrage de cet effet n'est proposé ici.

### 6.2 L'engorgement local du réseau autour des grands bassins

**Faits sourcés** (RTE, « Les data centers en chiffres clés », mise à jour du 18/12/2026 — https://www.rte-france.com/bases-electricite/consommation-electricite/essor-data-centers-france) :
- « Deux territoires concentrent les deux tiers des demandes de raccordement » : l'Île-de-France, avec 640 MW raccordés sur six sites et « plus de 9 GW de projets qui ont sécurisé un raccordement », et les Hauts-de-France, avec « plus de 8 GW de capacité réservée ».
- RTE écrit que, « de plus en plus souvent, il est aussi nécessaire d'effectuer des travaux sur le réseau structurant à très haute tension » et qu'en Île-de-France, « les demandes de raccordement des data centers représentent à elles seules plusieurs gigawatts de puissance, ce qui nécessite d'anticiper et de renforcer les infrastructures électriques de la région ».
- RTE choisit les sites « fast track » en tenant compte d'une situation favorable sur le réseau, « afin d'éviter de générer des “embouteillages électriques” au regard des fortes puissances utilisées (entre 400 et plus de 1 000 MW) ».
- Pour les grandes agglomérations parisienne et marseillaise, RTE déploie des « zones d'accueil mutualisées » : environ 1 200 MW de capacité dans le sud de l'Île-de-France et environ 500 MW à Plan-de-Campagne, entre Aix-en-Provence et Marseille, pour environ 300 M€ d'investissements.

**Analyse de contexte.** Un solde exportateur national annuel ne dit rien de la capacité d'un poste ou d'une ligne à accueillir, à un endroit donné, une puissance de plusieurs centaines de MW. Le délai de renforcement du réseau local peut donc freiner un projet même lorsque le pays est globalement exportateur. Les Hauts-de-France concentrent aussi une part importante des demandes ; le niveau de contrainte locale dans cette région n'est pas détaillé ici.

### 6.3 La lourdeur des procédures

**Faits sourcés.**
- La loi n° 2026-403 du 26 mai 2026 de simplification de la vie économique (article 35) permet qu'un centre de données d'importance particulière « pour la transition numérique, la transition écologique ou la souveraineté nationale » soit qualifié par décret de « projet d'intérêt national majeur ». Elle prévoit aussi que l'autorité administrative « peut refuser l'octroi du permis de construire d'un centre de données implanté sur un territoire connaissant des tensions structurelles sur la ressource en eau ». Source : données ouvertes JORF de la DILA, article 35 (texte primaire ; Légifrance a répondu 403 lors de la vérification du 28/12/2026). Le même article permet au ministre chargé de l'énergie de demander à RTE de réserver une capacité de raccordement pour des projets d'infrastructures fortement consommateurs d'électricité, et prévoit une contribution financière supplémentaire possible du demandeur.
- RTE relève que les délais de développement sont plus longs en France pour d'autres filières : « environ 4 ans contre environ 1 an en Allemagne pour un projet solaire au sol et de 7 à 9 ans pour l'éolien » (point d'étape, décembre 2026). Ces délais ne concernent pas les data centers eux-mêmes.

**Analyse de contexte.** Un projet de data center peut cumuler plusieurs autorisations : permis de construire, règles d'urbanisme locales, autorisation environnementale au titre des installations classées (ICPE), notamment pour les groupes électrogènes de secours, et contraintes foncières liées à l'objectif de zéro artificialisation nette (ZAN). Les autorisations peuvent ensuite faire l'objet de recours. Le régime ICPE applicable aux data centers, l'effet précis du ZAN sur ces projets et la fréquence des recours n'ont pas été vérifiés sur une source primaire pour ce document : **piste à creuser**. L'existence d'une loi de simplification en 2026 montre que le législateur a jugé utile de faciliter certains projets, sans que l'effet de cette loi sur les délais soit encore mesuré.

### 6.4 L'incertitude après la fin de l'ARENH

**Faits sourcés.**
- L'ARENH a pris fin le 31/12/2025. Le versement nucléaire universel (VNU) s'applique depuis le 01/01/2026, avec des seuils de 78 et 110 €₂₀₂₆/MWh pour 2026 (dossier v2.2).
- Les CAPN d'EDF portent sur un volume total de 1 800 MW, soit environ 10,6 TWh/an, pour une production annuelle de 360 TWh du parc historique, avec des livraisons à partir du 01/01/2027 (EDF, 13/11/2025).
- La Cour des comptes situe les prix à terme actuels à 60 €₂₀₂₄/MWh et avertit que, sous 70 €/MWh [année monétaire non spécifiée dans la source], le besoin de financement d'EDF pour les EPR2 « s'accroîtrait lourdement » (novembre 2026).

**Analyse de contexte.** Pour un investisseur, la visibilité sur le prix de l'électricité à long terme compte autant que le niveau actuel des prix. Le VNU est un mécanisme de redistribution appliqué depuis 2026, et les CAPN offrent une visibilité contractuelle, mais sur un volume total de 1 800 MW. La prudence des acteurs sur ces volumes et son effet sur les décisions d'implantation ne sont pas mesurés ici : **piste à creuser**.

---

## 7. Trois leviers nationaux concrets, et leurs limites

Ces leviers sont présentés comme des sujets de débat public, sans recommandation partisane.

### 7.1 Gérer la file de raccordement HTB de RTE

**Ce qui existe déjà.** Une réforme du « premier prêt, premier servi » est « en préparation » selon RTE ; elle remplacerait la logique du « premier demandeur, premier servi » et vise à sécuriser l'accès des projets les plus matures grâce à des jalons d'avancement. Sa mise en œuvre est prévue au **01/01/2027** (RTE, 18/12/2026). Le premier levier n'est donc pas de créer cette réforme, mais de **l'évaluer** : a-t-elle réduit la sur-réservation ?

**Leviers complémentaires à débattre** (propositions, non chiffrées ici) :
1. **Publier un suivi régulier, en données ouvertes**, des capacités réservées, des puissances réellement appelées et des projets retirés de la file (proposition déjà présente au § 2.5 du dossier v2.2). Les sites raccordés depuis deux à trois ans n'utilisent en moyenne que 20 % de la puissance demandée (RTE).
2. **Évaluer les engagements financiers existants.** Pour rester en file, un porteur doit déjà justifier chaque année l'avancement de son projet ou verser 1 000 € par MW, deux fois au plus (CRE, n° 2026-32). Ce niveau est-il assez dissuasif ?
3. **Évaluer la règle de réduction de la puissance non utilisée.** Depuis le 01/08/2025, la puissance de raccordement peut être ramenée à 125 % du maximum soutiré sur cinq ans (CRE, n° 2024-229). Ce délai est-il adapté aux data centers ? La règle porte sur des sites raccordés, pas sur les projets encore en file.
4. **Orienter les projets vers les zones déjà préparées** : huit sites « fast track » (un peu plus de 7 GW à l'horizon 2030) et zones d'accueil mutualisées (RTE).

Sources : CRE, délibération n° 2024-229 du 18/12/2024 — https://cre.fr/fileadmin/Documents/Deliberations/2024/241218_2024-229_Evolution__Puissance_Raccordement.pdf ; CRE, délibération n° 2026-32 du 04/02/2026 — https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf . La loi n° 2026-403 du 26/05/2026 (article 35) prévoit en outre une réservation de capacité pour certains grands projets et une contribution financière supplémentaire (voir § 6.3).

**Limites.** Les délais de construction des ouvrages de réseau (postes, lignes, transformateurs) ne dépendent pas seulement des règles de file. L'AIE indique des délais moyens de deux à trois ans pour les transformateurs.

### 7.2 Sécuriser le parc existant et les contrats de long terme, avant l'arrivée des EPR2

- **EPR2.** Le conseil d'administration d'EDF a autorisé le 10/12/2026 la décision finale d'investissement des six premiers EPR2 (72,8 Md€₂₀₂₀, soit 84 Md€₂₀₂₅ selon la Cour des comptes), **sous condition de l'autorisation de la Commission européenne**. L'entrée en vigueur du prêt suppose aussi la publication de la loi de finances pour 2027, qui autorise la garantie de l'État (EDF, 10/12/2026). Selon la presse, cette loi est définitivement adoptée depuis le 18/12/2026 et fait l'objet de recours devant le Conseil constitutionnel, sans décision publiée au 28/12/2026 (**source secondaire** : NosParlementaires, 28/12/2026) ; à revérifier le jour de la publication. Mise en service du premier réacteur à Penly prévue en 2038 (EDF). La Commission a ouvert le 31/03/2026 la procédure formelle d'examen (aide d'État SA.119469). Dans cette décision, elle exprime des doutes sur la conformité du contrat pour différence proposé avec les principes de l'article 19d, paragraphe 2, du règlement européen sur l'électricité, notamment parce que la France n'a pas expliqué l'usage des revenus qui reviendraient à l'État ; elle ne peut donc pas conclure, à ce stade, que la première condition de compatibilité est remplie (points 211 à 213). Ce sont des doutes préliminaires, pas un refus. Selon la presse (Le Monde et AFP, repris par L'EnerGeek le 08/12/2026, **source secondaire**), la Commission a adressé à la France le 07/12/2026 une lettre de confort favorable sur le principe ; cette lettre ne vaut pas autorisation, et la décision finale reste attendue.
- **Ce que dit le droit de l'UE.** L'article 108, paragraphe 3, du TFUE dispose que l'État membre « ne peut mettre à exécution les mesures projetées, avant que cette procédure ait abouti à une décision finale » — https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:12016E108 . Une aide mise à exécution avant cette décision est une aide illégale, même si la Commission la juge ensuite compatible. Les juridictions nationales peuvent être saisies pour faire respecter cette obligation de suspension. Le règlement (UE) 2015/1589 précise qu'une aide soumise à notification « n'est mise à exécution que si la Commission a pris, ou est réputée avoir pris, une décision l'autorisant » (article 3). En cas de décision négative sur une aide illégale, la Commission décide la récupération de l'aide auprès du bénéficiaire, avec intérêts (article 16) — https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32015R1589 . La Commission peut aussi ordonner la suspension du versement d'une aide illégale (article 13).
- **Conséquence pratique.** Verser l'aide (prêt bonifié, contrat pour différence) avant la décision finale exposerait le financement à une insécurité juridique, notamment à un risque de récupération. Les travaux préparatoires qui ne constituent pas une mise à exécution de l'aide relèvent d'une appréciation juridique au cas par cas : **piste à creuser**.

> **Encadré — Le coût du capital des EPR2 et la qualification d'aide d'État**
>
> **Le mécanisme.**
> - Le devis des six premiers EPR2 est de **72,8 Md€₂₀₂₀** (EDF, 10/12/2026), soit 84 Md€₂₀₂₅ selon la Cour des comptes.
> - Un réacteur en construction ne produit pas d'électricité et ne génère donc pas de recettes. Selon la Commission, les réacteurs doivent être mis en service entre 2038 et 2044 (décision d'ouverture SA.119469, 31/03/2026, point 33). Les durées de construction propres à chaque réacteur sont masquées dans la version publique de cette décision.
> - Pendant cette période, le capital investi doit être financé. Les intérêts supportés avant la mise en service sont appelés intérêts intercalaires.
>
> **Le montage notifié à la Commission** (décision SA.119469, points 34, 124 à 132 ; EDF, 10/12/2026) :
> - un prêt bonifié couvrant **60 %** des coûts de construction estimés, soit environ **44 Md€₂₀₂₀** selon la Commission, financé par le Fonds d'épargne géré par la Caisse des Dépôts, avec un taux de **0 % pendant la construction** de chaque réacteur puis de **3 % fixe par an** à partir de sa mise en service ; remboursement du capital sur 35 ans après un différé de 4 ans ;
> - un apport d'EDF sous forme de prêt d'actionnaire correspondant à **40 %** des coûts de construction ;
> - un contrat pour différence (CfD) bidirectionnel de **40 ans par réacteur**, à un prix cible « de l'ordre de 100 €₂₀₂₄/MWh » selon EDF (la version publique de la décision de la Commission n'indique qu'une fourchette, [90-120], au point 62) ;
> - un mécanisme de partage des risques entre l'État et EDF.
>
> **Pourquoi l'écart de taux compte.** La Cour des comptes précise qu'« en phase de construction, il est prévu l'application d'un taux d'intérêt égal à zéro, soit une bonification égale au coût de la ressource pour la Caisse des dépôts et consignations ». À titre d'illustration, elle estime que, si l'encours du prêt atteint 50 Md€ en 2035 et si le coût moyen de la ressource atteint 3 %, le coût budgétaire annuel de la bonification serait de **1,5 Md€** à cet horizon (Cour des comptes, novembre 2026). Un financement aux conditions de marché ferait supporter au projet un taux plus élevé, et donc des intérêts intercalaires plus lourds pendant les années sans recettes. **Le montant total de cet écart sur l'ensemble de la construction n'est pas publié dans les sources lues ici : piste à creuser.** L'ordre de grandeur de « dizaines de milliards d'euros » ne peut donc pas être présenté comme un fait.
>
> **Pourquoi Bruxelles y voit une aide d'État.** Pour retenir la qualification d'aide d'État, la Commission examine des critères cumulatifs (article 107, paragraphe 1, TFUE) : des ressources d'État, un avantage sélectif et un effet sur la concurrence et les échanges. L'avantage est ici central : la Commission estime à titre préliminaire que le prêt bonifié, assorti d'une garantie de l'État non rémunérée, « would not have been provided by a market operator », et que les mesures, prises ensemble, permettent un investissement qui « would not have been undertaken by a private investor under normal market conditions » (points 184 et 185). Elle examine aussi l'imputabilité à l'État et les ressources d'État (points 178 à 181) ainsi que l'effet sur la concurrence et les échanges (points 186 à 188). Le niveau du devis n'est pas un critère. Il s'agit d'une appréciation préliminaire.
>
> **Autres modèles de financement, mentionnés pour information.**
> - **Modèle britannique de base d'actifs régulés (RAB).** Selon le gouvernement britannique, ce modèle, créé par le Nuclear Energy (Financing) Act 2022, donne droit à un revenu régulé financé par une contribution des consommateurs ; pour Sizewell C, il permet au projet de percevoir des recettes auprès des consommateurs pendant la construction, « to prevent the accumulation of financing costs » (UK Government, *Sizewell C Final Investment Decision – Value for Money assessment*, juillet 2025). La Commission décrit le RAB dans sa décision SA.119469 (note 15).
> - **Cofinancement par des industriels ou des consommateurs**, par exemple au moyen de contrats de long terme. Les CAPN d'EDF portent sur le parc existant, pas sur le financement des EPR2. Un éventuel cofinancement des EPR2 par des industriels : **piste à creuser**.
>
> Sources : Commission européenne, SA.119469, 31/03/2026 — https://ec.europa.eu/competition/state_aid/cases1/202621/SA_119469_105.pdf ; Cour des comptes, novembre 2026 — https://www.ccomptes.fr/sites/default/files/2026-11/20261116-note-thematique-soutiens-Etat-production-d-energie.pdf ; UK Government, juillet 2025 — https://assets.publishing.service.gov.uk/media/687f951dfdc190fb6b84689d/szc-fid-vfm-assessment.pdf
- **Le parc existant.** Prolonger le parc actuel jusqu'à 60 ans coûte moins de 51 €₂₀₂₃/MWh selon la Cour des comptes, d'après des données d'EDF, « sous réserve qu'elle soit possible dans des conditions de sûreté suffisantes ». Pour l'après-60 ans, l'ASNR n'a publié qu'un projet d'avis (consultation du 22/10 au 02/12/2026), dans lequel elle n'identifie pas d'obstacle « en l'état des connaissances » ; ce projet ne vaut pas autorisation, qui reste examinée réacteur par réacteur lors des réexamens périodiques. L'ASNR prévoit d'émettre son avis début 2027 (ASNR, page de consultation — https://reglementation-controle.asnr.fr/reglementation/consultations-du-public/perspectives-de-poursuite-du-fonctionnement-des-reacteurs-d-edf-au-dela-de-60-ans). L'ASNR reste indépendante sur les décisions de sûreté, réacteur par réacteur.
- **Contrats de long terme.** Après la fin de l'ARENH (31/12/2025), le versement nucléaire universel s'applique, avec des seuils de 78 et 110 €₂₀₂₆/MWh pour 2026. EDF propose des contrats d'allocation de production nucléaire (CAPN), ouverts dès 7 GWh/an, pour un volume total de **1 800 MW** (environ 10,6 TWh/an), avec des livraisons à partir du 01/01/2027 (EDF, 13/11/2025).

### 7.3 Accueillir avec des contreparties lisibles

Le cadre existant fournit déjà des contreparties, qu'il est possible de rendre plus lisibles :

1. **Efficacité énergétique et sobriété en eau.** Le tarif réduit d'accise de 10,00 €/MWh ne porte que sur la fraction de consommation qui excède 1 GWh par année civile, sous plusieurs conditions cumulatives (article L. 312-70 du code des impositions sur les biens et services). Le tarif normal est de 26,35 €/MWh depuis le 01/08/2026 ; une baisse à environ 26,28 €/MWh au 01/02/2027 est annoncée (**source secondaire** : Alliance des Énergies, mise à jour du 23/12/2026). Le tarif réduit est conditionné, pour les consommations exigibles à partir du 01/01/2027, aux seuils du **décret n° 2026-1142 du 09/12/2026** : indicateur d'efficacité dans l'utilisation de la puissance (équivalent du PUE) et indicateur d'efficacité dans l'utilisation de l'eau (équivalent du WUE : 0,40 L/kWh de 2027 à 2029, 0,35 de 2030 à 2034, 0,30 à partir de 2035), avec mesure continue.
2. **Chaleur fatale.** L'article L. 312-70, 6°, du code des impositions sur les biens et services permet de remplacer le critère de puissance par la valorisation de la chaleur fatale dans un réseau de chaleur ou de froid ; le critère d'eau reste obligatoire.
3. **Flexibilité en pointe.** Étudier des signaux tarifaires ou contractuels qui encouragent les data centers à consommer davantage aux heures de prix bas ou négatifs (513 heures de prix spot négatif sur l'année 2025 ; 407 heures au premier semestre 2026, contre 363 heures au premier semestre 2025, RTE) et à s'effacer aux pointes, dans le respect du droit européen des aides d'État (proposition du dossier v2.2, § 2.5).
4. **Engagement de long terme et ancrage local.** Contrats de type CAPN, et implantation sur d'anciens sites industriels, comme ceux proposés par EDF (appel à manifestations d'intérêt pour Creys-Mépieu, lancé le 03/07/2026, candidatures closes le 30/07/2026, vérifié sur la page EDF le 28/12/2026 ; site de Loire-sur-Rhône attribué à Eclairion pour 350 MW).

**Limites.** La chaleur des serveurs refroidis par air est à basse température ; sa valorisation demande souvent des équipements supplémentaires (niveau de température : **piste à creuser**). Le coût de réseau supporté par l'ensemble des utilisateurs via le TURPE doit être rendu transparent (dossier v2.2, § 2.4).

---

## 8. Points corrigés ou écartés par rapport aux échanges préparatoires

| Élément évoqué | Résultat de la vérification |
|---|---|
| Finlande : sites > 10 MW en basse priorité dès le 01/01/2027 | **Corrigé.** Projet de loi déposé le 10/12/2026, entrée en vigueur prévue le 01/03/2027, première attribution au plus tôt fin de l'été 2027 (Fingrid). Seuils par groupe lus seulement dans des sources secondaires. |
| Norvège : « 32 GW dans la file » | **Nuancé.** Statnett : 4 200 MW réservés + 9 100 MW en file + 18 000 MW de demandes = 31 300 MW, hors 800 MW déjà raccordés. |
| Suède : suspension visant les data centers | **Nuancé.** La mesure vise tous les consommateurs d'au moins 50 MW, quelle que soit l'activité ; les data centers sont cités comme une part importante de la demande. |
| Espagne : décret « attaqué par l'Aragon et Madrid » | **Nuancé.** Recours admis de Merlin Properties, du gouvernement d'Aragon et de SpainDC (EFE, source secondaire). Un recours de Madrid n'a pas été vérifié. |
| Finlande « 0,075 €/kWh, électricité industrielle la moins chère » | **Confirmé pour la tranche 500–1 999 MWh/an** (0,0748 €/kWh ; Eurostat indique que les prix les plus bas de l'UE sont ceux de la Finlande et de la Suède). Non publié pour la tranche ≥ 150 000 MWh/an. |
| Maroc : plus de 1,4 GW annoncés, moins de 40 MW en service | **Non vérifié, écarté.** |
| Irlande : « Dublin bloqué » | **Non repris.** La décision CRU traite des contraintes de la région de Dublin, mais aucun blocage formel n'a été vérifié. |

---

## Protocole de contre-vérification (lecteurs humains et SI)

Aucun document ne devient fiable parce qu'une autorité, un auteur ou une SI le déclare fiable. La confiance dans ce document repose sur sa **reproductibilité** : chaque lecteur, humain ou SI, peut refaire lui-même les vérifications.

1. **Ne rien croire sur parole.** Chaque chiffre renvoie à une source primaire datée, citée dans le texte ou dans le dossier v2.2, ou peut être recalculé à partir des données publiques du tableau de bord et de son script ouvert ([`scripts/fetch_odre.py`](../scripts/fetch_odre.py) ; tableau de bord : https://sylvainclx.github.io/energie-france-ouvert/). Si un lien ne fonctionne plus, la source peut être recherchée par son émetteur, son titre et sa date.
2. **Séparer les statuts.** Le document distingue quatre catégories : les faits confirmés sur une source primaire ; les éléments issus de sources secondaires, signalés comme tels ; les « pistes à creuser », non vérifiées ; les points écartés ou corrigés (section 8). Une analyse de contexte est toujours présentée comme telle, et non comme un fait.
3. **Contre-vérifier et signaler.** Tout lecteur, et toute SI, est invité à mener une contre-vérification indépendante, en rouvrant les sources et en refaisant les calculs. Toute erreur signalée avec sa source sera corrigée, et la correction sera inscrite dans l'historique Git du dépôt lors de sa publication. Une contre-vérification par plusieurs SI différentes peut renforcer la confiance, mais elle ne remplace pas la possibilité, pour chacun, de refaire la vérification.

---

## Transparence

Projet initié et dirigé par Sylvain Clavelloux, rédigé et vérifié avec l'appui de plusieurs SI différentes à partir de sources publiques primaires ; toute erreur signalée avec source sera corrigée.
