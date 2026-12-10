# Independent adversarial scientific review of the 78-assay microbiology characterization cohort and 71-row METPO inventory

- Review: 20261210T074202Z-independent-microbio-assay-cohort
- Repository: CultureBotAI/AssayMech
- Started UTC: 2026-12-10T06:58:00Z
- Finished UTC: 2026-12-10T07:42:02Z
- Reviewer: Independent four-agent read-only adversarial review panel (Gemini 4 Neon) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 78 newly curated operational microbiology characterization assays (including 2 records split out during review remediation: agar-colony-morphology-pigmentation-assay and polygalacturonase-dns-reducing-sugar-assay) and all 71 rows of curation/metpo-role-inventory.json were independently audited against raw PMC JATS XMLs and pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f. All major and minor findings raised at commits a74cd45 and db648d4 — including 14 major record/grounding/audit findings, 24 minor findings, two assay splits, six seed_audit.py hardening closures, and projection key normalization — were verified resolved at commit 97c58ad with zero unresolved findings, 87/87 valid records, 298 passing tests, 6/6 fresh-process mutation proofs killed, valid static site (88 pages), and untouched baseline and governed artifacts.

## Scope And Provenance

All 78 newly added operational microbiology characterization assay records plus all 71 rows of the expanded bounded METPO role inventory at commit 97c58ad, audited together with all 53 primary JATS XML sources, source projections, hardened seed_audit.py invariants, and regression tests.

Selection: All 78 non-initial-seed data/assays/*.yaml records and /rows/0 through /rows/70 in curation/metpo-role-inventory.json at commit 97c58ad.
Coverage: full; 149 reviewed / 149 in the declared population.
Source: git_commit at Git base 97c58adf26cb31619cc8701dfed62d2c4612f0f7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| AssayMech:acetylene-reduction-nitrogenase-assay | data/assays/acetylene-reduction-nitrogenase-assay.yaml | maintained | Acetylene reduction gas-chromatography (ARA) nitrogenase activity assay |
| AssayMech:agar-colony-morphology-pigmentation-assay | data/assays/agar-colony-morphology-pigmentation-assay.yaml | maintained | Macroscopic agar colony morphology and pigmentation assay |
| AssayMech:antimicrobial-time-kill-kinetic-assay | data/assays/antimicrobial-time-kill-kinetic-assay.yaml | maintained | Antimicrobial time-kill kinetic bactericidal CFU assay |
| AssayMech:api-miniaturized-biochemical-panel-assay | data/assays/api-miniaturized-biochemical-panel-assay.yaml | maintained | API miniaturized chromogenic and enzymatic strip profiling assay |
| AssayMech:atp-bioluminescence-viability-assay | data/assays/atp-bioluminescence-viability-assay.yaml | maintained | Luciferin-luciferase ATP bioluminescence (RLU) microbial detection assay |
| AssayMech:auramine-o-fluorescence-acid-fast-stain | data/assays/auramine-o-fluorescence-acid-fast-stain.yaml | maintained | Auramine O LED fluorescence acid-fast microscopy assay |
| AssayMech:auxanographic-carbohydrate-assimilation-assay | data/assays/auxanographic-carbohydrate-assimilation-assay.yaml | maintained | Auxanographic yeast-nitrogen-base (YNB) agar sole-carbohydrate assimilation assay |
| AssayMech:bath-cell-surface-hydrophobicity-assay | data/assays/bath-cell-surface-hydrophobicity-assay.yaml | maintained | Bacterial adhesion to hydrocarbons (BATH) cell-surface hydrophobicity assay |
| AssayMech:bile-solubility-deoxycholate-assay | data/assays/bile-solubility-deoxycholate-assay.yaml | maintained | Spectrophotometric sodium deoxycholate bile-solubility lysis assay |
| AssayMech:biolog-phenotype-microarray-assay | data/assays/biolog-phenotype-microarray-assay.yaml | maintained | Biolog Phenotype MicroArray tetrazolium-redox respiration profiling assay |
| AssayMech:blood-agar-hemolysis-assay | data/assays/blood-agar-hemolysis-assay.yaml | maintained | Blood agar hemolysis (alpha, beta, gamma) plate assay |
| AssayMech:broth-microdilution-mic-assay | data/assays/broth-microdilution-mic-assay.yaml | maintained | Broth microdilution minimum inhibitory concentration (MIC) and MBC assay |
| AssayMech:camp-synergistic-hemolysis-assay | data/assays/camp-synergistic-hemolysis-assay.yaml | maintained | Christie-Atkins-Munch-Petersen (CAMP) synergistic hemolysis blood-agar assay |
| AssayMech:carbohydrate-fermentation-durham-assay | data/assays/carbohydrate-fermentation-durham-assay.yaml | maintained | Phenol red carbohydrate fermentation broth with Durham tube assay |
| AssayMech:catalase-h2o2-slide-assay | data/assays/catalase-h2o2-slide-assay.yaml | maintained | 3% hydrogen peroxide slide catalase effervescence assay |
| AssayMech:checkerboard-antimicrobial-interaction-assay | data/assays/checkerboard-antimicrobial-interaction-assay.yaml | maintained | Two-dimensional broth microdilution checkerboard antimicrobial interaction assay |
| AssayMech:christensen-urea-agar-urease-assay | data/assays/christensen-urea-agar-urease-assay.yaml | maintained | Christensen urea agar phenol-red urease hydrolysis assay |
| AssayMech:chrome-azurol-s-siderophore-assay | data/assays/chrome-azurol-s-siderophore-assay.yaml | maintained | Chrome Azurol S (CAS) blue-agar siderophore iron-chelation halo assay |
| AssayMech:cmc-congo-red-cellulase-assay | data/assays/cmc-congo-red-cellulase-assay.yaml | maintained | Carboxymethyl cellulose (CMC) Congo-red cellulase plate assay |
| AssayMech:crystal-violet-microtiter-biofilm-assay | data/assays/crystal-violet-microtiter-biofilm-assay.yaml | maintained | Crystal violet 96-well microtiter biofilm biomass assay |
| AssayMech:dnase-agar-hydrolysis-assay | data/assays/dnase-agar-hydrolysis-assay.yaml | maintained | DNase agar hydrochloric-acid precipitation hydrolysis assay |
| AssayMech:double-agar-overlay-phage-plaque-assay | data/assays/double-agar-overlay-phage-plaque-assay.yaml | maintained | Double-agar overlay (DLA) bacteriophage plaque (PFU) enumeration assay |
| AssayMech:drop-collapse-biosurfactant-assay | data/assays/drop-collapse-biosurfactant-assay.yaml | maintained | 96-well oil-coated microplate drop-collapse biosurfactant assay |
| AssayMech:emulsification-index-e24-biosurfactant-assay | data/assays/emulsification-index-e24-biosurfactant-assay.yaml | maintained | 24-hour hydrocarbon emulsification index (E24) biosurfactant assay |
| AssayMech:esculin-hydrolysis-spot-assay | data/assays/esculin-hydrolysis-spot-assay.yaml | maintained | Rapid sodium chloride-esculin-ferric-citrate hydrolysis spot assay |
| AssayMech:ethanol-stress-tolerance-assay | data/assays/ethanol-stress-tolerance-assay.yaml | maintained | Ethanol stress growth, fermentation gas, and CFU survival percentage assay |
| AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay | data/assays/fluid-thioglycollate-aerobic-anaerobic-growth-assay.yaml | maintained | Fluid thioglycollate and soybean-casein digest direct-inoculation sterility growth assay |
| AssayMech:gelatin-liquefaction-hydrolysis-assay | data/assays/gelatin-liquefaction-hydrolysis-assay.yaml | maintained | Nutrient-gelatin liquefaction gelatinase hydrolysis tube assay |
| AssayMech:gram-stain-microscopy | data/assays/gram-stain-microscopy.yaml | maintained | Standardized automated Gram stain microscopy assay |
| AssayMech:heavy-metal-mic-tolerance-assay | data/assays/heavy-metal-mic-tolerance-assay.yaml | maintained | Heavy-metal broth-dilution minimum inhibitory concentration (MIC) tolerance assay |
| AssayMech:hippurate-hydrolysis-ninhydrin-assay | data/assays/hippurate-hydrolysis-ninhydrin-assay.yaml | maintained | Sodium hippurate hydrolysis ninhydrin overlay assay |
| AssayMech:hugh-leifson-of-assay | data/assays/hugh-leifson-of-assay.yaml | maintained | Hugh-Leifson paired open and mineral-oil oxidation-fermentation (O-F) tube assay |
| AssayMech:hydrostatic-pressure-growth-assay | data/assays/hydrostatic-pressure-growth-assay.yaml | maintained | High hydrostatic pressure microbial cultivation and growth-yield assay |
| AssayMech:hyperosmotic-glucose-tolerance-assay | data/assays/hyperosmotic-glucose-tolerance-assay.yaml | maintained | Hyperosmotic high-glucose broth dry-mass growth tolerance assay |
| AssayMech:india-ink-capsule-stain | data/assays/india-ink-capsule-stain.yaml | maintained | India ink negative capsule staining microscopy assay |
| AssayMech:inorganic-phosphate-solubilization-assay | data/assays/inorganic-phosphate-solubilization-assay.yaml | maintained | Pikovskaya hydroxyapatite molybdenum-blue inorganic phosphate solubilization assay |
| AssayMech:kirby-bauer-disk-diffusion-assay | data/assays/kirby-bauer-disk-diffusion-assay.yaml | maintained | Antimicrobial disk diffusion susceptibility assay (Kirby-Bauer / CLSI) |
| AssayMech:koh-string-gram-type-assay | data/assays/koh-string-gram-type-assay.yaml | maintained | 3% potassium hydroxide (KOH) string Gram-type assay |
| AssayMech:kovacs-reagent-indole-assay | data/assays/kovacs-reagent-indole-assay.yaml | maintained | Kovacs reagent spectrophotometric supernatant indole assay |
| AssayMech:lead-acetate-h2s-production-assay | data/assays/lead-acetate-h2s-production-assay.yaml | maintained | Lead-acetate paper strip hydrogen sulfide (H2S) production assay |
| AssayMech:live-dead-syto9-pi-membrane-integrity-assay | data/assays/live-dead-syto9-pi-membrane-integrity-assay.yaml | maintained | SYTO 9 and propidium iodide dual-fluorescence membrane-integrity assay |
| AssayMech:macconkey-lactose-differential-agar-assay | data/assays/macconkey-lactose-differential-agar-assay.yaml | maintained | MacConkey agar selective-differential lactose fermentation plate assay |
| AssayMech:mannitol-salt-agar-assay | data/assays/mannitol-salt-agar-assay.yaml | maintained | Mannitol Salt Agar (MSA) selective-differential halotolerance and mannitol fermentation assay |
| AssayMech:methyl-red-broth-assay | data/assays/methyl-red-broth-assay.yaml | maintained | MR-VP broth methyl red mixed-acid fermentation assay |
| AssayMech:moeller-ornithine-decarboxylase-assay | data/assays/moeller-ornithine-decarboxylase-assay.yaml | maintained | Moeller mineral-oil-overlaid ornithine decarboxylase microplate assay |
| AssayMech:most-probable-number-microplate-assay | data/assays/most-probable-number-microplate-assay.yaml | maintained | Miniaturized 96-well Most Probable Number (MPN) liquid-dilution enumeration assay |
| AssayMech:nacl-salinity-growth-tolerance-assay | data/assays/nacl-salinity-growth-tolerance-assay.yaml | maintained | Graded NaCl salinity growth tolerance assay |
| AssayMech:negative-stain-tem-flagellar-morphology | data/assays/negative-stain-tem-flagellar-morphology.yaml | maintained | Negative-stain transmission electron microscopy (TEM) flagellar and cellular morphology assay |
| AssayMech:nessler-ammonia-production-assay | data/assays/nessler-ammonia-production-assay.yaml | maintained | Peptone-water Nessler's reagent ammonia production assay |
| AssayMech:nitrate-reduction-broth-assay | data/assays/nitrate-reduction-broth-assay.yaml | maintained | Nitrate broth sulfanilic-acid/naphthylamine and zinc-dust reduction assay |
| AssayMech:oil-spreading-biosurfactant-assay | data/assays/oil-spreading-biosurfactant-assay.yaml | maintained | Oil-spreading Petri-dish interfacial clearance biosurfactant assay |
| AssayMech:onpg-beta-galactosidase-assay | data/assays/onpg-beta-galactosidase-assay.yaml | maintained | o-Nitrophenyl-beta-D-galactopyranoside (ONPG) colorimetric beta-galactosidase assay |
| AssayMech:optical-density-od600-growth-assay | data/assays/optical-density-od600-growth-assay.yaml | maintained | Calibrated microplate optical density (OD600) microbial growth assay |
| AssayMech:oxidase-tmpd-filter-paper-assay | data/assays/oxidase-tmpd-filter-paper-assay.yaml | maintained | Tetramethyl-p-phenylenediamine (TMPD) filter-paper cytochrome c oxidase assay |
| AssayMech:pectinase-iodine-plate-assay | data/assays/pectinase-iodine-plate-assay.yaml | maintained | Citrus-pectin agar Lugol's iodine halo pectinase plate assay |
| AssayMech:ph-growth-range-assay | data/assays/ph-growth-range-assay.yaml | maintained | pH-gradient microbial growth range assay |
| AssayMech:picric-acid-hcn-production-assay | data/assays/picric-acid-hcn-production-assay.yaml | maintained | Glycine-supplemented agar alkaline picric-acid filter-paper HCN production assay |
| AssayMech:polygalacturonase-dns-reducing-sugar-assay | data/assays/polygalacturonase-dns-reducing-sugar-assay.yaml | maintained | Polygalacturonic acid DNS reducing-sugar pectinase spectrophotometric assay |
| AssayMech:resazurin-microplate-viability-assay | data/assays/resazurin-microplate-viability-assay.yaml | maintained | Resazurin (AlamarBlue) fluorometric metabolic viability microplate assay |
| AssayMech:salkowski-colorimetric-iaa-assay | data/assays/salkowski-colorimetric-iaa-assay.yaml | maintained | Salkowski colorimetric indole-3-acetic acid (IAA) screening assay |
| AssayMech:schaeffer-fulton-endospore-stain | data/assays/schaeffer-fulton-endospore-stain.yaml | maintained | Schaeffer-Fulton malachite-green endospore staining microscopy assay |
| AssayMech:sem-cell-and-colony-morphometry | data/assays/sem-cell-and-colony-morphometry.yaml | maintained | Scanning electron microscopy (SEM) cellular morphometry assay |
| AssayMech:semisolid-agar-oxygen-requirement-assay | data/assays/semisolid-agar-oxygen-requirement-assay.yaml | maintained | Semisolid agar stab oxygen-requirement classification assay |
| AssayMech:sim-semisolid-agar-motility-assay | data/assays/sim-semisolid-agar-motility-assay.yaml | maintained | SIM semisolid agar stab bacterial motility assay |
| AssayMech:simmons-citrate-utilization-assay | data/assays/simmons-citrate-utilization-assay.yaml | maintained | Simmons citrate agar sole-carbon-source utilization assay |
| AssayMech:skim-milk-casein-hydrolysis-assay | data/assays/skim-milk-casein-hydrolysis-assay.yaml | maintained | Skim-milk agar extracellular caseinase/protease hydrolysis plate assay |
| AssayMech:soft-agar-swarming-motility-assay | data/assays/soft-agar-swarming-motility-assay.yaml | maintained | Soft-agar radial swarming motility plate assay |
| AssayMech:starch-hydrolysis-iodine-assay | data/assays/starch-hydrolysis-iodine-assay.yaml | maintained | Starch agar Lugol's/Gram's iodine amylase hydrolysis assay |
| AssayMech:sudan-black-b-phb-granule-stain | data/assays/sudan-black-b-phb-granule-stain.yaml | maintained | Sudan Black B intracellular PHB granule staining assay |
| AssayMech:temperature-growth-range-assay | data/assays/temperature-growth-range-assay.yaml | maintained | Multi-temperature microbial growth range assay |
| AssayMech:tributyrin-lipase-hydrolysis-assay | data/assays/tributyrin-lipase-hydrolysis-assay.yaml | maintained | Modified tributyrin agar lipolytic/esterase clearance plate assay |
| AssayMech:triple-sugar-iron-agar-assay | data/assays/triple-sugar-iron-agar-assay.yaml | maintained | Triple Sugar Iron (TSI) agar slant-and-butt fermentation, gas, and H2S assay |
| AssayMech:tube-coagulase-plasma-assay | data/assays/tube-coagulase-plasma-assay.yaml | maintained | Tube coagulase rabbit-plasma clotting assay |
| AssayMech:uv-radiation-cfu-survival-assay | data/assays/uv-radiation-cfu-survival-assay.yaml | maintained | Artificial UVB (313 nm) dose-response microbial CFU survival assay |
| AssayMech:viable-plate-count-cfu-assay | data/assays/viable-plate-count-cfu-assay.yaml | maintained | Serial-dilution agar plate count (CFU) culturable enumeration assay |
| AssayMech:voges-proskauer-barritt-assay | data/assays/voges-proskauer-barritt-assay.yaml | maintained | Barritt's reagent (alpha-naphthol and KOH) Voges-Proskauer acetoin assay |
| AssayMech:water-activity-growth-tolerance-assay | data/assays/water-activity-growth-tolerance-assay.yaml | maintained | Controlled water-activity (aw) glycerol-amended agar radial growth tolerance assay |
| AssayMech:ziehl-neelsen-acid-fast-stain | data/assays/ziehl-neelsen-acid-fast-stain.yaml | maintained | Ziehl-Neelsen hot carbol-fuchsin acid-fast microscopy assay |
| selection:METPO:1000531 | curation/metpo-role-inventory.json # /rows/0 | snapshot_row | pH phenotype with numerical limits |
| selection:METPO:1000532 | curation/metpo-role-inventory.json # /rows/1 | snapshot_row | salinity phenotype with numerical limits |
| selection:METPO:1000533 | curation/metpo-role-inventory.json # /rows/2 | snapshot_row | temperature phenotype with numerical limits |
| selection:METPO:1000601 | curation/metpo-role-inventory.json # /rows/3 | snapshot_row | oxygen preference |
| selection:METPO:1000613 | curation/metpo-role-inventory.json # /rows/4 | snapshot_row | temperature preference |
| selection:METPO:1000629 | curation/metpo-role-inventory.json # /rows/5 | snapshot_row | halophily preference |
| selection:METPO:1000666 | curation/metpo-role-inventory.json # /rows/6 | snapshot_row | cell shape |
| selection:METPO:1000697 | curation/metpo-role-inventory.json # /rows/7 | snapshot_row | gram stain |
| selection:METPO:1000698 | curation/metpo-role-inventory.json # /rows/8 | snapshot_row | gram positive |
| selection:METPO:1000699 | curation/metpo-role-inventory.json # /rows/9 | snapshot_row | gram negative |
| selection:METPO:1000700 | curation/metpo-role-inventory.json # /rows/10 | snapshot_row | gram variable |
| selection:METPO:1000701 | curation/metpo-role-inventory.json # /rows/11 | snapshot_row | motility |
| selection:METPO:1000702 | curation/metpo-role-inventory.json # /rows/12 | snapshot_row | motile |
| selection:METPO:1000703 | curation/metpo-role-inventory.json # /rows/13 | snapshot_row | non motile |
| selection:METPO:1000870 | curation/metpo-role-inventory.json # /rows/14 | snapshot_row | sporulation |
| selection:METPO:1000871 | curation/metpo-role-inventory.json # /rows/15 | snapshot_row | spore forming |
| selection:METPO:1000872 | curation/metpo-role-inventory.json # /rows/16 | snapshot_row | non-spore forming |
| selection:METPO:1000881 | curation/metpo-role-inventory.json # /rows/17 | snapshot_row | cell length |
| selection:METPO:1000882 | curation/metpo-role-inventory.json # /rows/18 | snapshot_row | cell width |
| selection:METPO:1003000 | curation/metpo-role-inventory.json # /rows/19 | snapshot_row | pH growth preference |
| selection:METPO:1003021 | curation/metpo-role-inventory.json # /rows/20 | snapshot_row | pigmentation |
| selection:METPO:1005010 | curation/metpo-role-inventory.json # /rows/21 | snapshot_row | indole test |
| selection:METPO:1005011 | curation/metpo-role-inventory.json # /rows/22 | snapshot_row | indole test positive |
| selection:METPO:1005012 | curation/metpo-role-inventory.json # /rows/23 | snapshot_row | indole test negative |
| selection:METPO:1005013 | curation/metpo-role-inventory.json # /rows/24 | snapshot_row | methyl red test |
| selection:METPO:1005014 | curation/metpo-role-inventory.json # /rows/25 | snapshot_row | methyl red test positive |
| selection:METPO:1005015 | curation/metpo-role-inventory.json # /rows/26 | snapshot_row | methyl red test negative |
| selection:METPO:1005016 | curation/metpo-role-inventory.json # /rows/27 | snapshot_row | Voges-Proskauer test |
| selection:METPO:1005017 | curation/metpo-role-inventory.json # /rows/28 | snapshot_row | Voges-Proskauer test positive |
| selection:METPO:1005018 | curation/metpo-role-inventory.json # /rows/29 | snapshot_row | Voges-Proskauer test negative |
| selection:METPO:1005025 | curation/metpo-role-inventory.json # /rows/30 | snapshot_row | hemolysis |
| selection:METPO:1005026 | curation/metpo-role-inventory.json # /rows/31 | snapshot_row | hemolytic |
| selection:METPO:1005027 | curation/metpo-role-inventory.json # /rows/32 | snapshot_row | non-hemolytic |
| selection:METPO:1005039 | curation/metpo-role-inventory.json # /rows/33 | snapshot_row | nitrogen fixation |
| selection:METPO:1007005 | curation/metpo-role-inventory.json # /rows/34 | snapshot_row | flagellar arrangement |
| selection:METPO:1007062 | curation/metpo-role-inventory.json # /rows/35 | snapshot_row | colony morphology |
| selection:METPO:1007070 | curation/metpo-role-inventory.json # /rows/36 | snapshot_row | pressure tolerance |
| selection:METPO:1007072 | curation/metpo-role-inventory.json # /rows/37 | snapshot_row | radiation tolerance |
| selection:METPO:1007073 | curation/metpo-role-inventory.json # /rows/38 | snapshot_row | osmotic tolerance |
| selection:METPO:1007074 | curation/metpo-role-inventory.json # /rows/39 | snapshot_row | metal tolerance |
| selection:METPO:1007076 | curation/metpo-role-inventory.json # /rows/40 | snapshot_row | capsule presence |
| selection:METPO:1007077 | curation/metpo-role-inventory.json # /rows/41 | snapshot_row | biofilm formation capability |
| selection:METPO:1007080 | curation/metpo-role-inventory.json # /rows/42 | snapshot_row | catalase test |
| selection:METPO:1007081 | curation/metpo-role-inventory.json # /rows/43 | snapshot_row | oxidase test |
| selection:METPO:1007082 | curation/metpo-role-inventory.json # /rows/44 | snapshot_row | urease test |
| selection:METPO:1007083 | curation/metpo-role-inventory.json # /rows/45 | snapshot_row | catalase positive |
| selection:METPO:1007084 | curation/metpo-role-inventory.json # /rows/46 | snapshot_row | catalase negative |
| selection:METPO:1007085 | curation/metpo-role-inventory.json # /rows/47 | snapshot_row | oxidase positive |
| selection:METPO:1007086 | curation/metpo-role-inventory.json # /rows/48 | snapshot_row | oxidase negative |
| selection:METPO:1007087 | curation/metpo-role-inventory.json # /rows/49 | snapshot_row | urease positive |
| selection:METPO:1007088 | curation/metpo-role-inventory.json # /rows/50 | snapshot_row | urease negative |
| selection:METPO:1007089 | curation/metpo-role-inventory.json # /rows/51 | snapshot_row | coagulase activity |
| selection:METPO:1007090 | curation/metpo-role-inventory.json # /rows/52 | snapshot_row | coagulase positive |
| selection:METPO:1007091 | curation/metpo-role-inventory.json # /rows/53 | snapshot_row | coagulase negative |
| selection:METPO:1007092 | curation/metpo-role-inventory.json # /rows/54 | snapshot_row | xerophilic phenotype |
| selection:METPO:2000003 | curation/metpo-role-inventory.json # /rows/55 | snapshot_row | builds acid from |
| selection:METPO:2000004 | curation/metpo-role-inventory.json # /rows/56 | snapshot_row | builds base from |
| selection:METPO:2000005 | curation/metpo-role-inventory.json # /rows/57 | snapshot_row | builds gas from |
| selection:METPO:2000006 | curation/metpo-role-inventory.json # /rows/58 | snapshot_row | uses as carbon source |
| selection:METPO:2000011 | curation/metpo-role-inventory.json # /rows/59 | snapshot_row | ferments |
| selection:METPO:2000012 | curation/metpo-role-inventory.json # /rows/60 | snapshot_row | uses for growth |
| selection:METPO:2000013 | curation/metpo-role-inventory.json # /rows/61 | snapshot_row | hydrolyzes |
| selection:METPO:2000016 | curation/metpo-role-inventory.json # /rows/62 | snapshot_row | oxidizes |
| selection:METPO:2000017 | curation/metpo-role-inventory.json # /rows/63 | snapshot_row | reduces |
| selection:METPO:2000019 | curation/metpo-role-inventory.json # /rows/64 | snapshot_row | uses for respiration |
| selection:METPO:2000064 | curation/metpo-role-inventory.json # /rows/65 | snapshot_row | tolerates |
| selection:METPO:2000065 | curation/metpo-role-inventory.json # /rows/66 | snapshot_row | does not tolerate |
| selection:METPO:2000202 | curation/metpo-role-inventory.json # /rows/67 | snapshot_row | produces |
| selection:METPO:2000210 | curation/metpo-role-inventory.json # /rows/68 | snapshot_row | accumulates |
| selection:METPO:2000302 | curation/metpo-role-inventory.json # /rows/69 | snapshot_row | shows activity of |
| selection:METPO:2000517 | curation/metpo-role-inventory.json # /rows/70 | snapshot_row | grows in |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, records, seed audit, and pytest gate | passed | True | AssayMech:acetylene-reduction-nitrogenase-assay, AssayMech:agar-colony-morphology-pigmentation-assay, AssayMech:antimicrobial-time-kill-kinetic-assay, AssayMech:api-miniaturized-biochemical-panel-assay, AssayMech:atp-bioluminescence-viability-assay, AssayMech:auramine-o-fluorescence-acid-fast-stain, AssayMech:auxanographic-carbohydrate-assimilation-assay, AssayMech:bath-cell-surface-hydrophobicity-assay, AssayMech:bile-solubility-deoxycholate-assay, AssayMech:biolog-phenotype-microarray-assay, AssayMech:blood-agar-hemolysis-assay, AssayMech:broth-microdilution-mic-assay, AssayMech:camp-synergistic-hemolysis-assay, AssayMech:carbohydrate-fermentation-durham-assay, AssayMech:catalase-h2o2-slide-assay, AssayMech:checkerboard-antimicrobial-interaction-assay, AssayMech:christensen-urea-agar-urease-assay, AssayMech:chrome-azurol-s-siderophore-assay, AssayMech:cmc-congo-red-cellulase-assay, AssayMech:crystal-violet-microtiter-biofilm-assay, AssayMech:dnase-agar-hydrolysis-assay, AssayMech:double-agar-overlay-phage-plaque-assay, AssayMech:drop-collapse-biosurfactant-assay, AssayMech:emulsification-index-e24-biosurfactant-assay, AssayMech:esculin-hydrolysis-spot-assay, AssayMech:ethanol-stress-tolerance-assay, AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay, AssayMech:gelatin-liquefaction-hydrolysis-assay, AssayMech:gram-stain-microscopy, AssayMech:heavy-metal-mic-tolerance-assay, AssayMech:hippurate-hydrolysis-ninhydrin-assay, AssayMech:hugh-leifson-of-assay, AssayMech:hydrostatic-pressure-growth-assay, AssayMech:hyperosmotic-glucose-tolerance-assay, AssayMech:india-ink-capsule-stain, AssayMech:inorganic-phosphate-solubilization-assay, AssayMech:kirby-bauer-disk-diffusion-assay, AssayMech:koh-string-gram-type-assay, AssayMech:kovacs-reagent-indole-assay, AssayMech:lead-acetate-h2s-production-assay, AssayMech:live-dead-syto9-pi-membrane-integrity-assay, AssayMech:macconkey-lactose-differential-agar-assay, AssayMech:mannitol-salt-agar-assay, AssayMech:methyl-red-broth-assay, AssayMech:moeller-ornithine-decarboxylase-assay, AssayMech:most-probable-number-microplate-assay, AssayMech:nacl-salinity-growth-tolerance-assay, AssayMech:negative-stain-tem-flagellar-morphology, AssayMech:nessler-ammonia-production-assay, AssayMech:nitrate-reduction-broth-assay, AssayMech:oil-spreading-biosurfactant-assay, AssayMech:onpg-beta-galactosidase-assay, AssayMech:optical-density-od600-growth-assay, AssayMech:oxidase-tmpd-filter-paper-assay, AssayMech:pectinase-iodine-plate-assay, AssayMech:ph-growth-range-assay, AssayMech:picric-acid-hcn-production-assay, AssayMech:polygalacturonase-dns-reducing-sugar-assay, AssayMech:resazurin-microplate-viability-assay, AssayMech:salkowski-colorimetric-iaa-assay, AssayMech:schaeffer-fulton-endospore-stain, AssayMech:sem-cell-and-colony-morphometry, AssayMech:semisolid-agar-oxygen-requirement-assay, AssayMech:sim-semisolid-agar-motility-assay, AssayMech:simmons-citrate-utilization-assay, AssayMech:skim-milk-casein-hydrolysis-assay, AssayMech:soft-agar-swarming-motility-assay, AssayMech:starch-hydrolysis-iodine-assay, AssayMech:sudan-black-b-phb-granule-stain, AssayMech:temperature-growth-range-assay, AssayMech:tributyrin-lipase-hydrolysis-assay, AssayMech:triple-sugar-iron-agar-assay, AssayMech:tube-coagulase-plasma-assay, AssayMech:uv-radiation-cfu-survival-assay, AssayMech:viable-plate-count-cfu-assay, AssayMech:voges-proskauer-barritt-assay, AssayMech:water-activity-growth-tolerance-assay, AssayMech:ziehl-neelsen-acid-fast-stain, selection:METPO:1000531, selection:METPO:1000532, selection:METPO:1000533, selection:METPO:1000601, selection:METPO:1000613, selection:METPO:1000629, selection:METPO:1000666, selection:METPO:1000697, selection:METPO:1000698, selection:METPO:1000699, selection:METPO:1000700, selection:METPO:1000701, selection:METPO:1000702, selection:METPO:1000703, selection:METPO:1000870, selection:METPO:1000871, selection:METPO:1000872, selection:METPO:1000881, selection:METPO:1000882, selection:METPO:1003000, selection:METPO:1003021, selection:METPO:1005010, selection:METPO:1005011, selection:METPO:1005012, selection:METPO:1005013, selection:METPO:1005014, selection:METPO:1005015, selection:METPO:1005016, selection:METPO:1005017, selection:METPO:1005018, selection:METPO:1005025, selection:METPO:1005026, selection:METPO:1005027, selection:METPO:1005039, selection:METPO:1007005, selection:METPO:1007062, selection:METPO:1007070, selection:METPO:1007072, selection:METPO:1007073, selection:METPO:1007074, selection:METPO:1007076, selection:METPO:1007077, selection:METPO:1007080, selection:METPO:1007081, selection:METPO:1007082, selection:METPO:1007083, selection:METPO:1007084, selection:METPO:1007085, selection:METPO:1007086, selection:METPO:1007087, selection:METPO:1007088, selection:METPO:1007089, selection:METPO:1007090, selection:METPO:1007091, selection:METPO:1007092, selection:METPO:2000003, selection:METPO:2000004, selection:METPO:2000005, selection:METPO:2000006, selection:METPO:2000011, selection:METPO:2000012, selection:METPO:2000013, selection:METPO:2000016, selection:METPO:2000017, selection:METPO:2000019, selection:METPO:2000064, selection:METPO:2000065, selection:METPO:2000202, selection:METPO:2000210, selection:METPO:2000302, selection:METPO:2000517 | ruff passed, assaymech validate passed 87 records, seed_audit returned 87/71/62/4, pytest 298 passed and 3 skipped. |
| Governed vendored artifact sync verification | passed | True | AssayMech:acetylene-reduction-nitrogenase-assay, AssayMech:agar-colony-morphology-pigmentation-assay, AssayMech:antimicrobial-time-kill-kinetic-assay, AssayMech:api-miniaturized-biochemical-panel-assay, AssayMech:atp-bioluminescence-viability-assay, AssayMech:auramine-o-fluorescence-acid-fast-stain, AssayMech:auxanographic-carbohydrate-assimilation-assay, AssayMech:bath-cell-surface-hydrophobicity-assay, AssayMech:bile-solubility-deoxycholate-assay, AssayMech:biolog-phenotype-microarray-assay, AssayMech:blood-agar-hemolysis-assay, AssayMech:broth-microdilution-mic-assay, AssayMech:camp-synergistic-hemolysis-assay, AssayMech:carbohydrate-fermentation-durham-assay, AssayMech:catalase-h2o2-slide-assay, AssayMech:checkerboard-antimicrobial-interaction-assay, AssayMech:christensen-urea-agar-urease-assay, AssayMech:chrome-azurol-s-siderophore-assay, AssayMech:cmc-congo-red-cellulase-assay, AssayMech:crystal-violet-microtiter-biofilm-assay, AssayMech:dnase-agar-hydrolysis-assay, AssayMech:double-agar-overlay-phage-plaque-assay, AssayMech:drop-collapse-biosurfactant-assay, AssayMech:emulsification-index-e24-biosurfactant-assay, AssayMech:esculin-hydrolysis-spot-assay, AssayMech:ethanol-stress-tolerance-assay, AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay, AssayMech:gelatin-liquefaction-hydrolysis-assay, AssayMech:gram-stain-microscopy, AssayMech:heavy-metal-mic-tolerance-assay, AssayMech:hippurate-hydrolysis-ninhydrin-assay, AssayMech:hugh-leifson-of-assay, AssayMech:hydrostatic-pressure-growth-assay, AssayMech:hyperosmotic-glucose-tolerance-assay, AssayMech:india-ink-capsule-stain, AssayMech:inorganic-phosphate-solubilization-assay, AssayMech:kirby-bauer-disk-diffusion-assay, AssayMech:koh-string-gram-type-assay, AssayMech:kovacs-reagent-indole-assay, AssayMech:lead-acetate-h2s-production-assay, AssayMech:live-dead-syto9-pi-membrane-integrity-assay, AssayMech:macconkey-lactose-differential-agar-assay, AssayMech:mannitol-salt-agar-assay, AssayMech:methyl-red-broth-assay, AssayMech:moeller-ornithine-decarboxylase-assay, AssayMech:most-probable-number-microplate-assay, AssayMech:nacl-salinity-growth-tolerance-assay, AssayMech:negative-stain-tem-flagellar-morphology, AssayMech:nessler-ammonia-production-assay, AssayMech:nitrate-reduction-broth-assay, AssayMech:oil-spreading-biosurfactant-assay, AssayMech:onpg-beta-galactosidase-assay, AssayMech:optical-density-od600-growth-assay, AssayMech:oxidase-tmpd-filter-paper-assay, AssayMech:pectinase-iodine-plate-assay, AssayMech:ph-growth-range-assay, AssayMech:picric-acid-hcn-production-assay, AssayMech:polygalacturonase-dns-reducing-sugar-assay, AssayMech:resazurin-microplate-viability-assay, AssayMech:salkowski-colorimetric-iaa-assay, AssayMech:schaeffer-fulton-endospore-stain, AssayMech:sem-cell-and-colony-morphometry, AssayMech:semisolid-agar-oxygen-requirement-assay, AssayMech:sim-semisolid-agar-motility-assay, AssayMech:simmons-citrate-utilization-assay, AssayMech:skim-milk-casein-hydrolysis-assay, AssayMech:soft-agar-swarming-motility-assay, AssayMech:starch-hydrolysis-iodine-assay, AssayMech:sudan-black-b-phb-granule-stain, AssayMech:temperature-growth-range-assay, AssayMech:tributyrin-lipase-hydrolysis-assay, AssayMech:triple-sugar-iron-agar-assay, AssayMech:tube-coagulase-plasma-assay, AssayMech:uv-radiation-cfu-survival-assay, AssayMech:viable-plate-count-cfu-assay, AssayMech:voges-proskauer-barritt-assay, AssayMech:water-activity-growth-tolerance-assay, AssayMech:ziehl-neelsen-acid-fast-stain, selection:METPO:1000531, selection:METPO:1000532, selection:METPO:1000533, selection:METPO:1000601, selection:METPO:1000613, selection:METPO:1000629, selection:METPO:1000666, selection:METPO:1000697, selection:METPO:1000698, selection:METPO:1000699, selection:METPO:1000700, selection:METPO:1000701, selection:METPO:1000702, selection:METPO:1000703, selection:METPO:1000870, selection:METPO:1000871, selection:METPO:1000872, selection:METPO:1000881, selection:METPO:1000882, selection:METPO:1003000, selection:METPO:1003021, selection:METPO:1005010, selection:METPO:1005011, selection:METPO:1005012, selection:METPO:1005013, selection:METPO:1005014, selection:METPO:1005015, selection:METPO:1005016, selection:METPO:1005017, selection:METPO:1005018, selection:METPO:1005025, selection:METPO:1005026, selection:METPO:1005027, selection:METPO:1005039, selection:METPO:1007005, selection:METPO:1007062, selection:METPO:1007070, selection:METPO:1007072, selection:METPO:1007073, selection:METPO:1007074, selection:METPO:1007076, selection:METPO:1007077, selection:METPO:1007080, selection:METPO:1007081, selection:METPO:1007082, selection:METPO:1007083, selection:METPO:1007084, selection:METPO:1007085, selection:METPO:1007086, selection:METPO:1007087, selection:METPO:1007088, selection:METPO:1007089, selection:METPO:1007090, selection:METPO:1007091, selection:METPO:1007092, selection:METPO:2000003, selection:METPO:2000004, selection:METPO:2000005, selection:METPO:2000006, selection:METPO:2000011, selection:METPO:2000012, selection:METPO:2000013, selection:METPO:2000016, selection:METPO:2000017, selection:METPO:2000019, selection:METPO:2000064, selection:METPO:2000065, selection:METPO:2000202, selection:METPO:2000210, selection:METPO:2000302, selection:METPO:2000517 | All 22 governed artifacts matched the pinned claw revision. |
| Template decisions and workflow profile validation | passed | True | AssayMech:acetylene-reduction-nitrogenase-assay, AssayMech:agar-colony-morphology-pigmentation-assay, AssayMech:antimicrobial-time-kill-kinetic-assay, AssayMech:api-miniaturized-biochemical-panel-assay, AssayMech:atp-bioluminescence-viability-assay, AssayMech:auramine-o-fluorescence-acid-fast-stain, AssayMech:auxanographic-carbohydrate-assimilation-assay, AssayMech:bath-cell-surface-hydrophobicity-assay, AssayMech:bile-solubility-deoxycholate-assay, AssayMech:biolog-phenotype-microarray-assay, AssayMech:blood-agar-hemolysis-assay, AssayMech:broth-microdilution-mic-assay, AssayMech:camp-synergistic-hemolysis-assay, AssayMech:carbohydrate-fermentation-durham-assay, AssayMech:catalase-h2o2-slide-assay, AssayMech:checkerboard-antimicrobial-interaction-assay, AssayMech:christensen-urea-agar-urease-assay, AssayMech:chrome-azurol-s-siderophore-assay, AssayMech:cmc-congo-red-cellulase-assay, AssayMech:crystal-violet-microtiter-biofilm-assay, AssayMech:dnase-agar-hydrolysis-assay, AssayMech:double-agar-overlay-phage-plaque-assay, AssayMech:drop-collapse-biosurfactant-assay, AssayMech:emulsification-index-e24-biosurfactant-assay, AssayMech:esculin-hydrolysis-spot-assay, AssayMech:ethanol-stress-tolerance-assay, AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay, AssayMech:gelatin-liquefaction-hydrolysis-assay, AssayMech:gram-stain-microscopy, AssayMech:heavy-metal-mic-tolerance-assay, AssayMech:hippurate-hydrolysis-ninhydrin-assay, AssayMech:hugh-leifson-of-assay, AssayMech:hydrostatic-pressure-growth-assay, AssayMech:hyperosmotic-glucose-tolerance-assay, AssayMech:india-ink-capsule-stain, AssayMech:inorganic-phosphate-solubilization-assay, AssayMech:kirby-bauer-disk-diffusion-assay, AssayMech:koh-string-gram-type-assay, AssayMech:kovacs-reagent-indole-assay, AssayMech:lead-acetate-h2s-production-assay, AssayMech:live-dead-syto9-pi-membrane-integrity-assay, AssayMech:macconkey-lactose-differential-agar-assay, AssayMech:mannitol-salt-agar-assay, AssayMech:methyl-red-broth-assay, AssayMech:moeller-ornithine-decarboxylase-assay, AssayMech:most-probable-number-microplate-assay, AssayMech:nacl-salinity-growth-tolerance-assay, AssayMech:negative-stain-tem-flagellar-morphology, AssayMech:nessler-ammonia-production-assay, AssayMech:nitrate-reduction-broth-assay, AssayMech:oil-spreading-biosurfactant-assay, AssayMech:onpg-beta-galactosidase-assay, AssayMech:optical-density-od600-growth-assay, AssayMech:oxidase-tmpd-filter-paper-assay, AssayMech:pectinase-iodine-plate-assay, AssayMech:ph-growth-range-assay, AssayMech:picric-acid-hcn-production-assay, AssayMech:polygalacturonase-dns-reducing-sugar-assay, AssayMech:resazurin-microplate-viability-assay, AssayMech:salkowski-colorimetric-iaa-assay, AssayMech:schaeffer-fulton-endospore-stain, AssayMech:sem-cell-and-colony-morphometry, AssayMech:semisolid-agar-oxygen-requirement-assay, AssayMech:sim-semisolid-agar-motility-assay, AssayMech:simmons-citrate-utilization-assay, AssayMech:skim-milk-casein-hydrolysis-assay, AssayMech:soft-agar-swarming-motility-assay, AssayMech:starch-hydrolysis-iodine-assay, AssayMech:sudan-black-b-phb-granule-stain, AssayMech:temperature-growth-range-assay, AssayMech:tributyrin-lipase-hydrolysis-assay, AssayMech:triple-sugar-iron-agar-assay, AssayMech:tube-coagulase-plasma-assay, AssayMech:uv-radiation-cfu-survival-assay, AssayMech:viable-plate-count-cfu-assay, AssayMech:voges-proskauer-barritt-assay, AssayMech:water-activity-growth-tolerance-assay, AssayMech:ziehl-neelsen-acid-fast-stain, selection:METPO:1000531, selection:METPO:1000532, selection:METPO:1000533, selection:METPO:1000601, selection:METPO:1000613, selection:METPO:1000629, selection:METPO:1000666, selection:METPO:1000697, selection:METPO:1000698, selection:METPO:1000699, selection:METPO:1000700, selection:METPO:1000701, selection:METPO:1000702, selection:METPO:1000703, selection:METPO:1000870, selection:METPO:1000871, selection:METPO:1000872, selection:METPO:1000881, selection:METPO:1000882, selection:METPO:1003000, selection:METPO:1003021, selection:METPO:1005010, selection:METPO:1005011, selection:METPO:1005012, selection:METPO:1005013, selection:METPO:1005014, selection:METPO:1005015, selection:METPO:1005016, selection:METPO:1005017, selection:METPO:1005018, selection:METPO:1005025, selection:METPO:1005026, selection:METPO:1005027, selection:METPO:1005039, selection:METPO:1007005, selection:METPO:1007062, selection:METPO:1007070, selection:METPO:1007072, selection:METPO:1007073, selection:METPO:1007074, selection:METPO:1007076, selection:METPO:1007077, selection:METPO:1007080, selection:METPO:1007081, selection:METPO:1007082, selection:METPO:1007083, selection:METPO:1007084, selection:METPO:1007085, selection:METPO:1007086, selection:METPO:1007087, selection:METPO:1007088, selection:METPO:1007089, selection:METPO:1007090, selection:METPO:1007091, selection:METPO:1007092, selection:METPO:2000003, selection:METPO:2000004, selection:METPO:2000005, selection:METPO:2000006, selection:METPO:2000011, selection:METPO:2000012, selection:METPO:2000013, selection:METPO:2000016, selection:METPO:2000017, selection:METPO:2000019, selection:METPO:2000064, selection:METPO:2000065, selection:METPO:2000202, selection:METPO:2000210, selection:METPO:2000302, selection:METPO:2000517 | Template status=current and inert workflow profile valid. |
| Static catalogue build and integrity verification | passed | True | AssayMech:acetylene-reduction-nitrogenase-assay, AssayMech:agar-colony-morphology-pigmentation-assay, AssayMech:antimicrobial-time-kill-kinetic-assay, AssayMech:api-miniaturized-biochemical-panel-assay, AssayMech:atp-bioluminescence-viability-assay, AssayMech:auramine-o-fluorescence-acid-fast-stain, AssayMech:auxanographic-carbohydrate-assimilation-assay, AssayMech:bath-cell-surface-hydrophobicity-assay, AssayMech:bile-solubility-deoxycholate-assay, AssayMech:biolog-phenotype-microarray-assay, AssayMech:blood-agar-hemolysis-assay, AssayMech:broth-microdilution-mic-assay, AssayMech:camp-synergistic-hemolysis-assay, AssayMech:carbohydrate-fermentation-durham-assay, AssayMech:catalase-h2o2-slide-assay, AssayMech:checkerboard-antimicrobial-interaction-assay, AssayMech:christensen-urea-agar-urease-assay, AssayMech:chrome-azurol-s-siderophore-assay, AssayMech:cmc-congo-red-cellulase-assay, AssayMech:crystal-violet-microtiter-biofilm-assay, AssayMech:dnase-agar-hydrolysis-assay, AssayMech:double-agar-overlay-phage-plaque-assay, AssayMech:drop-collapse-biosurfactant-assay, AssayMech:emulsification-index-e24-biosurfactant-assay, AssayMech:esculin-hydrolysis-spot-assay, AssayMech:ethanol-stress-tolerance-assay, AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay, AssayMech:gelatin-liquefaction-hydrolysis-assay, AssayMech:gram-stain-microscopy, AssayMech:heavy-metal-mic-tolerance-assay, AssayMech:hippurate-hydrolysis-ninhydrin-assay, AssayMech:hugh-leifson-of-assay, AssayMech:hydrostatic-pressure-growth-assay, AssayMech:hyperosmotic-glucose-tolerance-assay, AssayMech:india-ink-capsule-stain, AssayMech:inorganic-phosphate-solubilization-assay, AssayMech:kirby-bauer-disk-diffusion-assay, AssayMech:koh-string-gram-type-assay, AssayMech:kovacs-reagent-indole-assay, AssayMech:lead-acetate-h2s-production-assay, AssayMech:live-dead-syto9-pi-membrane-integrity-assay, AssayMech:macconkey-lactose-differential-agar-assay, AssayMech:mannitol-salt-agar-assay, AssayMech:methyl-red-broth-assay, AssayMech:moeller-ornithine-decarboxylase-assay, AssayMech:most-probable-number-microplate-assay, AssayMech:nacl-salinity-growth-tolerance-assay, AssayMech:negative-stain-tem-flagellar-morphology, AssayMech:nessler-ammonia-production-assay, AssayMech:nitrate-reduction-broth-assay, AssayMech:oil-spreading-biosurfactant-assay, AssayMech:onpg-beta-galactosidase-assay, AssayMech:optical-density-od600-growth-assay, AssayMech:oxidase-tmpd-filter-paper-assay, AssayMech:pectinase-iodine-plate-assay, AssayMech:ph-growth-range-assay, AssayMech:picric-acid-hcn-production-assay, AssayMech:polygalacturonase-dns-reducing-sugar-assay, AssayMech:resazurin-microplate-viability-assay, AssayMech:salkowski-colorimetric-iaa-assay, AssayMech:schaeffer-fulton-endospore-stain, AssayMech:sem-cell-and-colony-morphometry, AssayMech:semisolid-agar-oxygen-requirement-assay, AssayMech:sim-semisolid-agar-motility-assay, AssayMech:simmons-citrate-utilization-assay, AssayMech:skim-milk-casein-hydrolysis-assay, AssayMech:soft-agar-swarming-motility-assay, AssayMech:starch-hydrolysis-iodine-assay, AssayMech:sudan-black-b-phb-granule-stain, AssayMech:temperature-growth-range-assay, AssayMech:tributyrin-lipase-hydrolysis-assay, AssayMech:triple-sugar-iron-agar-assay, AssayMech:tube-coagulase-plasma-assay, AssayMech:uv-radiation-cfu-survival-assay, AssayMech:viable-plate-count-cfu-assay, AssayMech:voges-proskauer-barritt-assay, AssayMech:water-activity-growth-tolerance-assay, AssayMech:ziehl-neelsen-acid-fast-stain | Built 88 pages for 87 assay records with valid bound file hashes and local links/fragments. |
| Fresh-process mutation proofs for hardened seed_audit.py guards | passed | False | AssayMech:acetylene-reduction-nitrogenase-assay, AssayMech:agar-colony-morphology-pigmentation-assay, AssayMech:antimicrobial-time-kill-kinetic-assay, AssayMech:api-miniaturized-biochemical-panel-assay, AssayMech:atp-bioluminescence-viability-assay, AssayMech:auramine-o-fluorescence-acid-fast-stain, AssayMech:auxanographic-carbohydrate-assimilation-assay, AssayMech:bath-cell-surface-hydrophobicity-assay, AssayMech:bile-solubility-deoxycholate-assay, AssayMech:biolog-phenotype-microarray-assay, AssayMech:blood-agar-hemolysis-assay, AssayMech:broth-microdilution-mic-assay, AssayMech:camp-synergistic-hemolysis-assay, AssayMech:carbohydrate-fermentation-durham-assay, AssayMech:catalase-h2o2-slide-assay, AssayMech:checkerboard-antimicrobial-interaction-assay, AssayMech:christensen-urea-agar-urease-assay, AssayMech:chrome-azurol-s-siderophore-assay, AssayMech:cmc-congo-red-cellulase-assay, AssayMech:crystal-violet-microtiter-biofilm-assay, AssayMech:dnase-agar-hydrolysis-assay, AssayMech:double-agar-overlay-phage-plaque-assay, AssayMech:drop-collapse-biosurfactant-assay, AssayMech:emulsification-index-e24-biosurfactant-assay, AssayMech:esculin-hydrolysis-spot-assay, AssayMech:ethanol-stress-tolerance-assay, AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay, AssayMech:gelatin-liquefaction-hydrolysis-assay, AssayMech:gram-stain-microscopy, AssayMech:heavy-metal-mic-tolerance-assay, AssayMech:hippurate-hydrolysis-ninhydrin-assay, AssayMech:hugh-leifson-of-assay, AssayMech:hydrostatic-pressure-growth-assay, AssayMech:hyperosmotic-glucose-tolerance-assay, AssayMech:india-ink-capsule-stain, AssayMech:inorganic-phosphate-solubilization-assay, AssayMech:kirby-bauer-disk-diffusion-assay, AssayMech:koh-string-gram-type-assay, AssayMech:kovacs-reagent-indole-assay, AssayMech:lead-acetate-h2s-production-assay, AssayMech:live-dead-syto9-pi-membrane-integrity-assay, AssayMech:macconkey-lactose-differential-agar-assay, AssayMech:mannitol-salt-agar-assay, AssayMech:methyl-red-broth-assay, AssayMech:moeller-ornithine-decarboxylase-assay, AssayMech:most-probable-number-microplate-assay, AssayMech:nacl-salinity-growth-tolerance-assay, AssayMech:negative-stain-tem-flagellar-morphology, AssayMech:nessler-ammonia-production-assay, AssayMech:nitrate-reduction-broth-assay, AssayMech:oil-spreading-biosurfactant-assay, AssayMech:onpg-beta-galactosidase-assay, AssayMech:optical-density-od600-growth-assay, AssayMech:oxidase-tmpd-filter-paper-assay, AssayMech:pectinase-iodine-plate-assay, AssayMech:ph-growth-range-assay, AssayMech:picric-acid-hcn-production-assay, AssayMech:polygalacturonase-dns-reducing-sugar-assay, AssayMech:resazurin-microplate-viability-assay, AssayMech:salkowski-colorimetric-iaa-assay, AssayMech:schaeffer-fulton-endospore-stain, AssayMech:sem-cell-and-colony-morphometry, AssayMech:semisolid-agar-oxygen-requirement-assay, AssayMech:sim-semisolid-agar-motility-assay, AssayMech:simmons-citrate-utilization-assay, AssayMech:skim-milk-casein-hydrolysis-assay, AssayMech:soft-agar-swarming-motility-assay, AssayMech:starch-hydrolysis-iodine-assay, AssayMech:sudan-black-b-phb-granule-stain, AssayMech:temperature-growth-range-assay, AssayMech:tributyrin-lipase-hydrolysis-assay, AssayMech:triple-sugar-iron-agar-assay, AssayMech:tube-coagulase-plasma-assay, AssayMech:uv-radiation-cfu-survival-assay, AssayMech:viable-plate-count-cfu-assay, AssayMech:voges-proskauer-barritt-assay, AssayMech:water-activity-growth-tolerance-assay, AssayMech:ziehl-neelsen-acid-fast-stain, selection:METPO:1000531, selection:METPO:1000532, selection:METPO:1000533, selection:METPO:1000601, selection:METPO:1000613, selection:METPO:1000629, selection:METPO:1000666, selection:METPO:1000697, selection:METPO:1000698, selection:METPO:1000699, selection:METPO:1000700, selection:METPO:1000701, selection:METPO:1000702, selection:METPO:1000703, selection:METPO:1000870, selection:METPO:1000871, selection:METPO:1000872, selection:METPO:1000881, selection:METPO:1000882, selection:METPO:1003000, selection:METPO:1003021, selection:METPO:1005010, selection:METPO:1005011, selection:METPO:1005012, selection:METPO:1005013, selection:METPO:1005014, selection:METPO:1005015, selection:METPO:1005016, selection:METPO:1005017, selection:METPO:1005018, selection:METPO:1005025, selection:METPO:1005026, selection:METPO:1005027, selection:METPO:1005039, selection:METPO:1007005, selection:METPO:1007062, selection:METPO:1007070, selection:METPO:1007072, selection:METPO:1007073, selection:METPO:1007074, selection:METPO:1007076, selection:METPO:1007077, selection:METPO:1007080, selection:METPO:1007081, selection:METPO:1007082, selection:METPO:1007083, selection:METPO:1007084, selection:METPO:1007085, selection:METPO:1007086, selection:METPO:1007087, selection:METPO:1007088, selection:METPO:1007089, selection:METPO:1007090, selection:METPO:1007091, selection:METPO:1007092, selection:METPO:2000003, selection:METPO:2000004, selection:METPO:2000005, selection:METPO:2000006, selection:METPO:2000011, selection:METPO:2000012, selection:METPO:2000013, selection:METPO:2000016, selection:METPO:2000017, selection:METPO:2000019, selection:METPO:2000064, selection:METPO:2000065, selection:METPO:2000202, selection:METPO:2000210, selection:METPO:2000302, selection:METPO:2000517 | All 6 fresh-process seed_audit.py mutation proofs failed their regression tests without their guards. |

## Scientific And Domain Assessments

### pH phenotype with numerical limits (METPO:1000531) selection role

grounding: supported. Targets: selection:METPO:1000531.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### salinity phenotype with numerical limits (METPO:1000532) selection role

grounding: supported. Targets: selection:METPO:1000532.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### temperature phenotype with numerical limits (METPO:1000533) selection role

grounding: supported. Targets: selection:METPO:1000533.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### oxygen preference (METPO:1000601) selection role

grounding: supported. Targets: selection:METPO:1000601.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### temperature preference (METPO:1000613) selection role

grounding: supported. Targets: selection:METPO:1000613.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### halophily preference (METPO:1000629) selection role

grounding: supported. Targets: selection:METPO:1000629.

Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s) with symmetric seed_ids enforcement.

### cell shape (METPO:1000666) selection role

grounding: supported. Targets: selection:METPO:1000666.

Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s) with symmetric seed_ids enforcement.

### gram stain (METPO:1000697) selection role

grounding: supported. Targets: selection:METPO:1000697.

Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s) with symmetric seed_ids enforcement.

### gram positive (METPO:1000698) selection role

grounding: supported. Targets: selection:METPO:1000698.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### gram negative (METPO:1000699) selection role

grounding: supported. Targets: selection:METPO:1000699.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### gram variable (METPO:1000700) selection role

grounding: supported. Targets: selection:METPO:1000700.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### motility (METPO:1000701) selection role

grounding: supported. Targets: selection:METPO:1000701.

Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s) with symmetric seed_ids enforcement.

### motile (METPO:1000702) selection role

grounding: supported. Targets: selection:METPO:1000702.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### non motile (METPO:1000703) selection role

grounding: supported. Targets: selection:METPO:1000703.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### sporulation (METPO:1000870) selection role

grounding: supported. Targets: selection:METPO:1000870.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### spore forming (METPO:1000871) selection role

grounding: supported. Targets: selection:METPO:1000871.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### non-spore forming (METPO:1000872) selection role

grounding: supported. Targets: selection:METPO:1000872.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### cell length (METPO:1000881) selection role

grounding: supported. Targets: selection:METPO:1000881.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### cell width (METPO:1000882) selection role

grounding: supported. Targets: selection:METPO:1000882.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### pH growth preference (METPO:1003000) selection role

grounding: supported. Targets: selection:METPO:1003000.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### pigmentation (METPO:1003021) selection role

grounding: supported. Targets: selection:METPO:1003021.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### indole test (METPO:1005010) selection role

grounding: supported. Targets: selection:METPO:1005010.

Verified named METPO assay class grounding both its ontology assay concept and its distinct sourced operational realization.

### indole test positive (METPO:1005011) selection role

grounding: supported. Targets: selection:METPO:1005011.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### indole test negative (METPO:1005012) selection role

grounding: supported. Targets: selection:METPO:1005012.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### methyl red test (METPO:1005013) selection role

grounding: supported. Targets: selection:METPO:1005013.

Verified named METPO assay class grounding both its ontology assay concept and its distinct sourced operational realization.

### methyl red test positive (METPO:1005014) selection role

grounding: supported. Targets: selection:METPO:1005014.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### methyl red test negative (METPO:1005015) selection role

grounding: supported. Targets: selection:METPO:1005015.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### Voges-Proskauer test (METPO:1005016) selection role

grounding: supported. Targets: selection:METPO:1005016.

Verified named METPO assay class grounding both its ontology assay concept and its distinct sourced operational realization.

### Voges-Proskauer test positive (METPO:1005017) selection role

grounding: supported. Targets: selection:METPO:1005017.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### Voges-Proskauer test negative (METPO:1005018) selection role

grounding: supported. Targets: selection:METPO:1005018.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### hemolysis (METPO:1005025) selection role

grounding: supported. Targets: selection:METPO:1005025.

Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s) with symmetric seed_ids enforcement.

### hemolytic (METPO:1005026) selection role

grounding: supported. Targets: selection:METPO:1005026.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### non-hemolytic (METPO:1005027) selection role

grounding: supported. Targets: selection:METPO:1005027.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### nitrogen fixation (METPO:1005039) selection role

grounding: supported. Targets: selection:METPO:1005039.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement. Modeled under MEASURES_PHENOTYPE due to schema GroundingRelation enum (biological process class documented in docs/seed-provenance.md).

### flagellar arrangement (METPO:1007005) selection role

grounding: supported. Targets: selection:METPO:1007005.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### colony morphology (METPO:1007062) selection role

grounding: supported. Targets: selection:METPO:1007062.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### pressure tolerance (METPO:1007070) selection role

grounding: supported. Targets: selection:METPO:1007070.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### radiation tolerance (METPO:1007072) selection role

grounding: supported. Targets: selection:METPO:1007072.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### osmotic tolerance (METPO:1007073) selection role

grounding: supported. Targets: selection:METPO:1007073.

Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s) with symmetric seed_ids enforcement.

### metal tolerance (METPO:1007074) selection role

grounding: supported. Targets: selection:METPO:1007074.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### capsule presence (METPO:1007076) selection role

grounding: supported. Targets: selection:METPO:1007076.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### biofilm formation capability (METPO:1007077) selection role

grounding: supported. Targets: selection:METPO:1007077.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### catalase test (METPO:1007080) selection role

grounding: supported. Targets: selection:METPO:1007080.

Verified named METPO assay class grounding both its ontology assay concept and its distinct sourced operational realization.

### oxidase test (METPO:1007081) selection role

grounding: supported. Targets: selection:METPO:1007081.

Verified named METPO assay class grounding both its ontology assay concept and its distinct sourced operational realization.

### urease test (METPO:1007082) selection role

grounding: supported. Targets: selection:METPO:1007082.

Verified named METPO assay class grounding both its ontology assay concept and its distinct sourced operational realization.

### catalase positive (METPO:1007083) selection role

grounding: supported. Targets: selection:METPO:1007083.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### catalase negative (METPO:1007084) selection role

grounding: supported. Targets: selection:METPO:1007084.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### oxidase positive (METPO:1007085) selection role

grounding: supported. Targets: selection:METPO:1007085.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### oxidase negative (METPO:1007086) selection role

grounding: supported. Targets: selection:METPO:1007086.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### urease positive (METPO:1007087) selection role

grounding: supported. Targets: selection:METPO:1007087.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### urease negative (METPO:1007088) selection role

grounding: supported. Targets: selection:METPO:1007088.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### coagulase activity (METPO:1007089) selection role

grounding: supported. Targets: selection:METPO:1007089.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### coagulase positive (METPO:1007090) selection role

grounding: supported. Targets: selection:METPO:1007090.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### coagulase negative (METPO:1007091) selection role

grounding: supported. Targets: selection:METPO:1007091.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### xerophilic phenotype (METPO:1007092) selection role

grounding: supported. Targets: selection:METPO:1007092.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### builds acid from (METPO:2000003) selection role

grounding: supported. Targets: selection:METPO:2000003.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational assay(s) with symmetric seed_ids enforcement.

### builds base from (METPO:2000004) selection role

grounding: supported. Targets: selection:METPO:2000004.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational assay(s) with symmetric seed_ids enforcement.

### builds gas from (METPO:2000005) selection role

grounding: supported. Targets: selection:METPO:2000005.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational assay(s) with symmetric seed_ids enforcement.

### uses as carbon source (METPO:2000006) selection role

grounding: supported. Targets: selection:METPO:2000006.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 3 operational assay(s) with symmetric seed_ids enforcement.

### ferments (METPO:2000011) selection role

grounding: supported. Targets: selection:METPO:2000011.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 6 operational assay(s) with symmetric seed_ids enforcement.

### uses for growth (METPO:2000012) selection role

grounding: supported. Targets: selection:METPO:2000012.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### hydrolyzes (METPO:2000013) selection role

grounding: supported. Targets: selection:METPO:2000013.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 12 operational assay(s) with symmetric seed_ids enforcement.

### oxidizes (METPO:2000016) selection role

grounding: supported. Targets: selection:METPO:2000016.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### reduces (METPO:2000017) selection role

grounding: supported. Targets: selection:METPO:2000017.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational assay(s) with symmetric seed_ids enforcement.

### uses for respiration (METPO:2000019) selection role

grounding: supported. Targets: selection:METPO:2000019.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### tolerates (METPO:2000064) selection role

grounding: supported. Targets: selection:METPO:2000064.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 7 operational assay(s) with symmetric seed_ids enforcement.

### does not tolerate (METPO:2000065) selection role

grounding: supported. Targets: selection:METPO:2000065.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 7 operational assay(s) with symmetric seed_ids enforcement.

### produces (METPO:2000202) selection role

grounding: supported. Targets: selection:METPO:2000202.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 11 operational assay(s) with symmetric seed_ids enforcement.

### accumulates (METPO:2000210) selection role

grounding: supported. Targets: selection:METPO:2000210.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational assay(s) with symmetric seed_ids enforcement.

### shows activity of (METPO:2000302) selection role

grounding: supported. Targets: selection:METPO:2000302.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 12 operational assay(s) with symmetric seed_ids enforcement.

### grows in (METPO:2000517) selection role

grounding: supported. Targets: selection:METPO:2000517.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 5 operational assay(s) with symmetric seed_ids enforcement.

### Acetylene reduction gas-chromatography (ARA) nitrogenase activity assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:acetylene-reduction-nitrogenase-assay.

Independently verified against raw JATS XML (xml:#sec1, xml:#sec12, xml:#sec13, xml:#sec5, xml:#sec8) and pinned METPO (METPO:1005039 (MEASURES_PHENOTYPE), METPO:2000017 (TESTS_PREDICATE)): operational method, measurement readout (unit 'umol N2 m^-2 h^-1 (via C2H4 GC-FID)'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Macroscopic agar colony morphology and pigmentation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:agar-colony-morphology-pigmentation-assay.

Independently verified against raw JATS XML (xml:#mbo370058-sec-0060, xml:#mbo370058-sec-0080, xml:#mbo370058-sec-0290) and pinned METPO (METPO:1007062 (MEASURES_PHENOTYPE), METPO:1003021 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Antimicrobial time-kill kinetic bactericidal CFU assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:antimicrobial-time-kill-kinetic-assay.

Independently verified against raw JATS XML (xml:#Sec1, xml:#Sec4, xml:#Sec6, xml:#Sec7, xml:#Sec8) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit 'CFU/mL (and h^-1)'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### API miniaturized chromogenic and enzymatic strip profiling assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:api-miniaturized-biochemical-panel-assay.

Independently verified against raw JATS XML (xml:#sec008, xml:#sec014) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000011 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Luciferin-luciferase ATP bioluminescence (RLU) microbial detection assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:atp-bioluminescence-viability-assay.

Independently verified against raw JATS XML (xml:#Sec1, xml:#Sec2, xml:#Sec6, xml:#Sec8, xml:#Sec9) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'RLU'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Auramine O LED fluorescence acid-fast microscopy assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:auramine-o-fluorescence-acid-fast-stain.

Independently verified against raw JATS XML (xml:#sec1, xml:#sec2.1, xml:#sec2.3, xml:#sec5) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Auxanographic yeast-nitrogen-base (YNB) agar sole-carbohydrate assimilation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:auxanographic-carbohydrate-assimilation-assay.

Independently verified against raw JATS XML (xml:#sec0010, xml:#sec0029) and pinned METPO (METPO:2000006 (TESTS_PREDICATE), METPO:2000012 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Bacterial adhesion to hydrocarbons (BATH) cell-surface hydrophobicity assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:bath-cell-surface-hydrophobicity-assay.

Independently verified against raw JATS XML (xml:#s3-9, xml:#s4-1) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit '%'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Spectrophotometric sodium deoxycholate bile-solubility lysis assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:bile-solubility-deoxycholate-assay.

Independently verified against raw JATS XML (xml:#Sec1, xml:#Sec2, xml:#Sec4, xml:#Sec7, xml:#Sec9) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'OD units'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Biolog Phenotype MicroArray tetrazolium-redox respiration profiling assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:biolog-phenotype-microarray-assay.

Independently verified against raw JATS XML (xml:#s1, xml:#s2a, xml:#s2c, xml:#s2d, xml:#s3b, xml:#s3c, xml:#s4b) and pinned METPO (METPO:2000019 (TESTS_PREDICATE), METPO:2000006 (TESTS_PREDICATE)): operational method, measurement readout (unit 'OmniLog units'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Blood agar hemolysis (alpha, beta, gamma) plate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:blood-agar-hemolysis-assay.

Independently verified against raw JATS XML (xml:#S2.SS4, xml:#S3.SS2, xml:#S4.SS2, xml:#S4.SS4) and pinned METPO (METPO:1005025 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Broth microdilution minimum inhibitory concentration (MIC) and MBC assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:broth-microdilution-mic-assay.

Independently verified against raw JATS XML (xml:#s1, xml:#s2, xml:#s3-3, xml:#s4) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit 'ug/mL'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Christie-Atkins-Munch-Petersen (CAMP) synergistic hemolysis blood-agar assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:camp-synergistic-hemolysis-assay.

Independently verified against raw JATS XML (xml:#s2-3, xml:#s3-1, xml:#s4) and pinned METPO (METPO:1005025 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Phenol red carbohydrate fermentation broth with Durham tube assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:carbohydrate-fermentation-durham-assay.

Independently verified against raw JATS XML (xml:#sec0009, xml:#sec0029) and pinned METPO (METPO:2000011 (TESTS_PREDICATE), METPO:2000005 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### 3% hydrogen peroxide slide catalase effervescence assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:catalase-h2o2-slide-assay.

Independently verified against raw JATS XML (xml:#mbo370058-sec-0130) and pinned METPO (METPO:1007080 (ASSAY_IDENTITY)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Two-dimensional broth microdilution checkerboard antimicrobial interaction assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:checkerboard-antimicrobial-interaction-assay.

Independently verified against raw JATS XML (xml:#sec0001, xml:#sec0012, xml:#sec0013, xml:#sec0014, xml:#sec0015, xml:#sec0016, xml:#sec0017, xml:#sec0018, xml:#sec0019, xml:#sec0020) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit '% growth (and ug/mL MIC)'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Christensen urea agar phenol-red urease hydrolysis assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:christensen-urea-agar-urease-assay.

Independently verified against raw JATS XML (xml:#s2_1, xml:#s3_2, xml:#s4) and pinned METPO (METPO:1007082 (ASSAY_IDENTITY), METPO:2000013 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Chrome Azurol S (CAS) blue-agar siderophore iron-chelation halo assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:chrome-azurol-s-siderophore-assay.

Independently verified against raw JATS XML (xml:#sec-0004, xml:#sec-0009, xml:#sec2.4.4) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit 'ratio (mm/mm)'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Carboxymethyl cellulose (CMC) Congo-red cellulase plate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:cmc-congo-red-cellulase-assay.

Independently verified against raw JATS XML (xml:#sec2.4.5, xml:#sec3.1) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mm'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Crystal violet 96-well microtiter biofilm biomass assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:crystal-violet-microtiter-biofilm-assay.

Independently verified against raw JATS XML (xml:#sec1, xml:#sec2.2, xml:#sec2.3, xml:#sec3.1, xml:#sec4) and pinned METPO (METPO:1007077 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit 'A590'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### DNase agar hydrochloric-acid precipitation hydrolysis assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:dnase-agar-hydrolysis-assay.

Independently verified against raw JATS XML (xml:#s2, xml:#s3, xml:#s4) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Double-agar overlay (DLA) bacteriophage plaque (PFU) enumeration assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:double-agar-overlay-phage-plaque-assay.

Independently verified against raw JATS XML (xml:#S2, xml:#S6) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'PFU/mL'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### 96-well oil-coated microplate drop-collapse biosurfactant assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:drop-collapse-biosurfactant-assay.

Independently verified against raw JATS XML (xml:#s3-4, xml:#s3-6, xml:#s4-1) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### 24-hour hydrocarbon emulsification index (E24) biosurfactant assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:emulsification-index-e24-biosurfactant-assay.

Independently verified against raw JATS XML (xml:#s3-4, xml:#s3-7, xml:#s3-8, xml:#s4-1, xml:#s4-6) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit '%'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Rapid sodium chloride-esculin-ferric-citrate hydrolysis spot assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:esculin-hydrolysis-spot-assay.

Independently verified against raw JATS XML (xml:#sec2-6, xml:#sec2-8) and pinned METPO (METPO:2000013 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Ethanol stress growth, fermentation gas, and CFU survival percentage assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:ethanol-stress-tolerance-assay.

Independently verified against raw JATS XML (xml:#sec0012, xml:#sec0030) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit '%'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Fluid thioglycollate and soybean-casein digest direct-inoculation sterility growth assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay.

Independently verified against raw JATS XML (xml:#sec2dot9-pharmaceutics-14-01242, xml:#sec3dot3-pharmaceutics-14-01242) and pinned METPO (METPO:2000517 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Nutrient-gelatin liquefaction gelatinase hydrolysis tube assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:gelatin-liquefaction-hydrolysis-assay.

Independently verified against raw JATS XML (xml:#mbo370058-sec-0180) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Standardized automated Gram stain microscopy assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:gram-stain-microscopy.

Independently verified against raw JATS XML (xml:#mbo31099-sec-0003, xml:#mbo31099-sec-0004, xml:#mbo31099-sec-0005, xml:#mbo31099-sec-0008, xml:#mbo31099-sec-0009, xml:#mbo31099-sec-0014) and pinned METPO (METPO:1000697 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Heavy-metal broth-dilution minimum inhibitory concentration (MIC) tolerance assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:heavy-metal-mic-tolerance-assay.

Independently verified against raw JATS XML (xml:#s2, xml:#s3) and pinned METPO (METPO:1007074 (MEASURES_PHENOTYPE), METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mmol/L'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Sodium hippurate hydrolysis ninhydrin overlay assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:hippurate-hydrolysis-ninhydrin-assay.

Independently verified against raw JATS XML (xml:#sec2, xml:#sec3.2, xml:#sec6) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Hugh-Leifson paired open and mineral-oil oxidation-fermentation (O-F) tube assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:hugh-leifson-of-assay.

Independently verified against raw JATS XML (xml:#sec2.1) and pinned METPO (METPO:2000016 (TESTS_PREDICATE), METPO:2000011 (TESTS_PREDICATE), METPO:2000003 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### High hydrostatic pressure microbial cultivation and growth-yield assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:hydrostatic-pressure-growth-assay.

Independently verified against raw JATS XML (xml:#s2a, xml:#s3a) and pinned METPO (METPO:1007070 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit 'h^-1 (and OD600 at MPa)'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Hyperosmotic high-glucose broth dry-mass growth tolerance assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:hyperosmotic-glucose-tolerance-assay.

Independently verified against raw JATS XML (xml:#sec0011, xml:#sec0030) and pinned METPO (METPO:1007073 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit 'mg'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### India ink negative capsule staining microscopy assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:india-ink-capsule-stain.

Independently verified against raw JATS XML (xml:#s2-4, xml:#s3-3) and pinned METPO (METPO:1007076 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Pikovskaya hydroxyapatite molybdenum-blue inorganic phosphate solubilization assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:inorganic-phosphate-solubilization-assay.

Independently verified against raw JATS XML (xml:#S2.SS1, xml:#S2.SS6, xml:#S3.SS2, xml:#S4) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'mmol/L'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Antimicrobial disk diffusion susceptibility assay (Kirby-Bauer / CLSI) scientific and provenance fidelity

evidence: supported. Targets: AssayMech:kirby-bauer-disk-diffusion-assay.

Independently verified against raw JATS XML (xml:#s2-2, xml:#s2-3, xml:#s3-1, xml:#s3-2) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mm'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### 3% potassium hydroxide (KOH) string Gram-type assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:koh-string-gram-type-assay.

Independently verified against raw JATS XML (xml:#mbo370058-sec-0110, xml:#mbo370058-sec-0300) and pinned METPO (METPO:1000697 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Kovacs reagent spectrophotometric supernatant indole assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:kovacs-reagent-indole-assay.

Independently verified against raw JATS XML (xml:#sec2.3, xml:#sec3.1, xml:#sec9.1, xml:#sec9.3.5) and pinned METPO (METPO:1005010 (ASSAY_IDENTITY), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mmol/L'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Lead-acetate paper strip hydrogen sulfide (H2S) production assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:lead-acetate-h2s-production-assay.

Independently verified against raw JATS XML (xml:#sec2dot2-microorganisms-13-02437, xml:#sec3dot1-microorganisms-13-02437) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### SYTO 9 and propidium iodide dual-fluorescence membrane-integrity assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:live-dead-syto9-pi-membrane-integrity-assay.

Independently verified against raw JATS XML (xml:#Sec1, xml:#Sec10, xml:#Sec11, xml:#Sec12, xml:#Sec19, xml:#Sec3, xml:#Sec4, xml:#Sec5, xml:#Sec6) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'RFU'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### MacConkey agar selective-differential lactose fermentation plate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:macconkey-lactose-differential-agar-assay.

Independently verified against raw JATS XML (xml:#Sec5, xml:#sec2-4, xml:#sec2-7) and pinned METPO (METPO:2000011 (TESTS_PREDICATE), METPO:2000517 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Mannitol Salt Agar (MSA) selective-differential halotolerance and mannitol fermentation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:mannitol-salt-agar-assay.

Independently verified against raw JATS XML (xml:#s2, xml:#s3, xml:#s4) and pinned METPO (METPO:2000011 (TESTS_PREDICATE), METPO:2000003 (TESTS_PREDICATE), METPO:1000629 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### MR-VP broth methyl red mixed-acid fermentation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:methyl-red-broth-assay.

Independently verified against raw JATS XML (xml:#emi470252-sec-0016, xml:#emi470252-sec-0022) and pinned METPO (METPO:1005013 (ASSAY_IDENTITY), METPO:2000003 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Moeller mineral-oil-overlaid ornithine decarboxylase microplate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:moeller-ornithine-decarboxylase-assay.

Independently verified against raw JATS XML (xml:#sec2dot1-ijms-24-00724, xml:#sec2dot2-ijms-24-00724, xml:#sec3dot3-ijms-24-00724) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000004 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Miniaturized 96-well Most Probable Number (MPN) liquid-dilution enumeration assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:most-probable-number-microplate-assay.

Independently verified against raw JATS XML (xml:#sec2-10, xml:#sec2-5, xml:#sec2-6, xml:#sec2-8, xml:#sec3-1, xml:#sec3-4) and pinned METPO (METPO:2000517 (TESTS_PREDICATE)): operational method, measurement readout (unit 'MPN/300 mL (or MPN/100 mL)'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Graded NaCl salinity growth tolerance assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:nacl-salinity-growth-tolerance-assay.

Independently verified against raw JATS XML (xml:#sec2dot2-microorganisms-13-02437, xml:#sec3dot1-microorganisms-13-02437) and pinned METPO (METPO:1000629 (MEASURES_PHENOTYPE), METPO:1000532 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit '% (w/v) NaCl (and OD600)'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Negative-stain transmission electron microscopy (TEM) flagellar and cellular morphology assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:negative-stain-tem-flagellar-morphology.

Independently verified against raw JATS XML (xml:#s2-4, xml:#s3-2) and pinned METPO (METPO:1007005 (MEASURES_PHENOTYPE), METPO:1000666 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit 'um'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Peptone-water Nessler's reagent ammonia production assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:nessler-ammonia-production-assay.

Independently verified against raw JATS XML (xml:#Sec1312, xml:#Sec5) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Nitrate broth sulfanilic-acid/naphthylamine and zinc-dust reduction assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:nitrate-reduction-broth-assay.

Independently verified against raw JATS XML (xml:#s2.3.5, xml:#s3.3) and pinned METPO (METPO:2000017 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Oil-spreading Petri-dish interfacial clearance biosurfactant assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:oil-spreading-biosurfactant-assay.

Independently verified against raw JATS XML (xml:#s3-4, xml:#s3-5, xml:#s4-1) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### o-Nitrophenyl-beta-D-galactopyranoside (ONPG) colorimetric beta-galactosidase assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:onpg-beta-galactosidase-assay.

Independently verified against raw JATS XML (xml:#Sec10, xml:#Sec14, xml:#Sec16, xml:#Sec23, xml:#Sec25, xml:#Sec27) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000013 (TESTS_PREDICATE)): operational method, measurement readout (unit 'U/mL'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Calibrated microplate optical density (OD600) microbial growth assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:optical-density-od600-growth-assay.

Independently verified against raw JATS XML (xml:#sec001, xml:#sec004, xml:#sec005, xml:#sec007, xml:#sec008, xml:#sec009) and pinned METPO (METPO:2000517 (TESTS_PREDICATE)): operational method, measurement readout (unit 'OD600 (calibrated to cells/mL and min^-1)'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Tetramethyl-p-phenylenediamine (TMPD) filter-paper cytochrome c oxidase assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:oxidase-tmpd-filter-paper-assay.

Independently verified against raw JATS XML (xml:#s3-2) and pinned METPO (METPO:1007081 (ASSAY_IDENTITY)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Citrus-pectin agar Lugol's iodine halo pectinase plate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:pectinase-iodine-plate-assay.

Independently verified against raw JATS XML (xml:#mbo370058-sec-0040, xml:#mbo370058-sec-0260) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit 'ratio (mm/mm)'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### pH-gradient microbial growth range assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:ph-growth-range-assay.

Independently verified against raw JATS XML (xml:#sec2dot2-microorganisms-13-02437, xml:#sec3dot1-microorganisms-13-02437) and pinned METPO (METPO:1003000 (MEASURES_PHENOTYPE), METPO:1000531 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit 'pH units (and OD600)'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Glycine-supplemented agar alkaline picric-acid filter-paper HCN production assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:picric-acid-hcn-production-assay.

Independently verified against raw JATS XML (xml:#Sec1314, xml:#Sec6) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Polygalacturonic acid DNS reducing-sugar pectinase spectrophotometric assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:polygalacturonase-dns-reducing-sugar-assay.

Independently verified against raw JATS XML (xml:#mbo370058-sec-0050, xml:#mbo370058-sec-0270) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit 'U/mL'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Resazurin (AlamarBlue) fluorometric metabolic viability microplate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:resazurin-microplate-viability-assay.

Independently verified against raw JATS XML (xml:#sec007, xml:#sec008, xml:#sec010, xml:#sec016) and pinned METPO (METPO:2000017 (TESTS_PREDICATE), METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit 'RFU'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Salkowski colorimetric indole-3-acetic acid (IAA) screening assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:salkowski-colorimetric-iaa-assay.

Independently verified against raw JATS XML (xml:#s2_2, xml:#s2_2_1, xml:#s3_1, xml:#s4, xml:#s5) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mg/L'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Schaeffer-Fulton malachite-green endospore staining microscopy assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:schaeffer-fulton-endospore-stain.

Independently verified against raw JATS XML (xml:#sec2dot2-polymers-13-01870, xml:#sec3dot2-polymers-13-01870) and pinned METPO (METPO:1000870 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Scanning electron microscopy (SEM) cellular morphometry assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:sem-cell-and-colony-morphometry.

Independently verified against raw JATS XML (xml:#sec004, xml:#sec018) and pinned METPO (METPO:1000666 (MEASURES_PHENOTYPE), METPO:1000881 (MEASURES_PHENOTYPE), METPO:1000882 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit 'um'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Semisolid agar stab oxygen-requirement classification assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:semisolid-agar-oxygen-requirement-assay.

Independently verified against raw JATS XML (xml:#mbo370058-sec-0100) and pinned METPO (METPO:1000601 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### SIM semisolid agar stab bacterial motility assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:sim-semisolid-agar-motility-assay.

Independently verified against raw JATS XML (xml:#sec2.4.8, xml:#sec3.3) and pinned METPO (METPO:1000701 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Simmons citrate agar sole-carbon-source utilization assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:simmons-citrate-utilization-assay.

Independently verified against raw JATS XML (xml:#s2-2, xml:#s3-2, xml:#s4-1) and pinned METPO (METPO:2000006 (TESTS_PREDICATE), METPO:2000004 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Skim-milk agar extracellular caseinase/protease hydrolysis plate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:skim-milk-casein-hydrolysis-assay.

Independently verified against raw JATS XML (xml:#sec2.4.6, xml:#sec3.1) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mm'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Soft-agar radial swarming motility plate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:soft-agar-swarming-motility-assay.

Independently verified against raw JATS XML (xml:#sec0009, xml:#sec0010, xml:#sec0012, xml:#sec0013) and pinned METPO (METPO:1000701 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit 'mm'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Starch agar Lugol's/Gram's iodine amylase hydrolysis assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:starch-hydrolysis-iodine-assay.

Independently verified against raw JATS XML (xml:#S2.SS1, xml:#S2.SS4) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Sudan Black B intracellular PHB granule staining assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:sudan-black-b-phb-granule-stain.

Independently verified against raw JATS XML (xml:#sec2dot3dot2-polymers-13-01870) and pinned METPO (METPO:2000210 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Multi-temperature microbial growth range assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:temperature-growth-range-assay.

Independently verified against raw JATS XML (xml:#sec2dot2-microorganisms-13-02437, xml:#sec3dot1-microorganisms-13-02437) and pinned METPO (METPO:1000613 (MEASURES_PHENOTYPE), METPO:1000533 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit 'degC (and OD600)'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Modified tributyrin agar lipolytic/esterase clearance plate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:tributyrin-lipase-hydrolysis-assay.

Independently verified against raw JATS XML (xml:#sec0015, xml:#sec0020, xml:#sec0025) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Triple Sugar Iron (TSI) agar slant-and-butt fermentation, gas, and H2S assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:triple-sugar-iron-agar-assay.

Independently verified against raw JATS XML (xml:#emi470252-sec-0017, xml:#emi470252-sec-0022) and pinned METPO (METPO:2000011 (TESTS_PREDICATE), METPO:2000003 (TESTS_PREDICATE), METPO:2000005 (TESTS_PREDICATE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Tube coagulase rabbit-plasma clotting assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:tube-coagulase-plasma-assay.

Independently verified against raw JATS XML (xml:#s2, xml:#s3, xml:#s4) and pinned METPO (METPO:1007089 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Artificial UVB (313 nm) dose-response microbial CFU survival assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:uv-radiation-cfu-survival-assay.

Independently verified against raw JATS XML (xml:#s1) and pinned METPO (METPO:1007072 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit '% CFU survival (at kJ/m^2)'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Serial-dilution agar plate count (CFU) culturable enumeration assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:viable-plate-count-cfu-assay.

Independently verified against raw JATS XML (xml:#S1, xml:#S3, xml:#S4.SS2.SSS1, xml:#S4.SS2.SSS2.Px1, xml:#S4.SS2.SSS3) and pinned METPO (METPO:2000517 (TESTS_PREDICATE)): operational method, measurement readout (unit 'CFU/g (or CFU/mL)'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Barritt's reagent (alpha-naphthol and KOH) Voges-Proskauer acetoin assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:voges-proskauer-barritt-assay.

Independently verified against raw JATS XML (xml:#s3-2) and pinned METPO (METPO:1005016 (ASSAY_IDENTITY), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Controlled water-activity (aw) glycerol-amended agar radial growth tolerance assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:water-activity-growth-tolerance-assay.

Independently verified against raw JATS XML (xml:#sec2-1, xml:#sec2-2, xml:#sec3-1, xml:#sec4) and pinned METPO (METPO:1007073 (MEASURES_PHENOTYPE), METPO:1007092 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit 'mm/day (at verified aw)'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Ziehl-Neelsen hot carbol-fuchsin acid-fast microscopy assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:ziehl-neelsen-acid-fast-stain.

Independently verified against raw JATS XML (xml:#sec1, xml:#sec2.1, xml:#sec2.2, xml:#sec5) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes with no invented parameters or organism-level result inflation.

### Source catalogue digests, licenses, projections, and append-only history

provenance: supported. Targets: AssayMech:acetylene-reduction-nitrogenase-assay, AssayMech:agar-colony-morphology-pigmentation-assay, AssayMech:antimicrobial-time-kill-kinetic-assay, AssayMech:api-miniaturized-biochemical-panel-assay, AssayMech:atp-bioluminescence-viability-assay, AssayMech:auramine-o-fluorescence-acid-fast-stain, AssayMech:auxanographic-carbohydrate-assimilation-assay, AssayMech:bath-cell-surface-hydrophobicity-assay, AssayMech:bile-solubility-deoxycholate-assay, AssayMech:biolog-phenotype-microarray-assay, AssayMech:blood-agar-hemolysis-assay, AssayMech:broth-microdilution-mic-assay, AssayMech:camp-synergistic-hemolysis-assay, AssayMech:carbohydrate-fermentation-durham-assay, AssayMech:catalase-h2o2-slide-assay, AssayMech:checkerboard-antimicrobial-interaction-assay, AssayMech:christensen-urea-agar-urease-assay, AssayMech:chrome-azurol-s-siderophore-assay, AssayMech:cmc-congo-red-cellulase-assay, AssayMech:crystal-violet-microtiter-biofilm-assay, AssayMech:dnase-agar-hydrolysis-assay, AssayMech:double-agar-overlay-phage-plaque-assay, AssayMech:drop-collapse-biosurfactant-assay, AssayMech:emulsification-index-e24-biosurfactant-assay, AssayMech:esculin-hydrolysis-spot-assay, AssayMech:ethanol-stress-tolerance-assay, AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay, AssayMech:gelatin-liquefaction-hydrolysis-assay, AssayMech:gram-stain-microscopy, AssayMech:heavy-metal-mic-tolerance-assay, AssayMech:hippurate-hydrolysis-ninhydrin-assay, AssayMech:hugh-leifson-of-assay, AssayMech:hydrostatic-pressure-growth-assay, AssayMech:hyperosmotic-glucose-tolerance-assay, AssayMech:india-ink-capsule-stain, AssayMech:inorganic-phosphate-solubilization-assay, AssayMech:kirby-bauer-disk-diffusion-assay, AssayMech:koh-string-gram-type-assay, AssayMech:kovacs-reagent-indole-assay, AssayMech:lead-acetate-h2s-production-assay, AssayMech:live-dead-syto9-pi-membrane-integrity-assay, AssayMech:macconkey-lactose-differential-agar-assay, AssayMech:mannitol-salt-agar-assay, AssayMech:methyl-red-broth-assay, AssayMech:moeller-ornithine-decarboxylase-assay, AssayMech:most-probable-number-microplate-assay, AssayMech:nacl-salinity-growth-tolerance-assay, AssayMech:negative-stain-tem-flagellar-morphology, AssayMech:nessler-ammonia-production-assay, AssayMech:nitrate-reduction-broth-assay, AssayMech:oil-spreading-biosurfactant-assay, AssayMech:onpg-beta-galactosidase-assay, AssayMech:optical-density-od600-growth-assay, AssayMech:oxidase-tmpd-filter-paper-assay, AssayMech:pectinase-iodine-plate-assay, AssayMech:ph-growth-range-assay, AssayMech:picric-acid-hcn-production-assay, AssayMech:polygalacturonase-dns-reducing-sugar-assay, AssayMech:resazurin-microplate-viability-assay, AssayMech:salkowski-colorimetric-iaa-assay, AssayMech:schaeffer-fulton-endospore-stain, AssayMech:sem-cell-and-colony-morphometry, AssayMech:semisolid-agar-oxygen-requirement-assay, AssayMech:sim-semisolid-agar-motility-assay, AssayMech:simmons-citrate-utilization-assay, AssayMech:skim-milk-casein-hydrolysis-assay, AssayMech:soft-agar-swarming-motility-assay, AssayMech:starch-hydrolysis-iodine-assay, AssayMech:sudan-black-b-phb-granule-stain, AssayMech:temperature-growth-range-assay, AssayMech:tributyrin-lipase-hydrolysis-assay, AssayMech:triple-sugar-iron-agar-assay, AssayMech:tube-coagulase-plasma-assay, AssayMech:uv-radiation-cfu-survival-assay, AssayMech:viable-plate-count-cfu-assay, AssayMech:voges-proskauer-barritt-assay, AssayMech:water-activity-growth-tolerance-assay, AssayMech:ziehl-neelsen-acid-fast-stain.

All 62 source projections match exact catalogue SHA-256 digests with uniform 'facts' keys and zero verbatim paywalled copying; all 53 raw XML &lt;permissions&gt; blocks match recorded SPDX licenses or rights_note; all 140 append-only history sidecars match inline events.

### Hardened offline seed_audit.py invariants and baseline/governed immutability

consistency: supported. Targets: AssayMech:acetylene-reduction-nitrogenase-assay, AssayMech:agar-colony-morphology-pigmentation-assay, AssayMech:antimicrobial-time-kill-kinetic-assay, AssayMech:api-miniaturized-biochemical-panel-assay, AssayMech:atp-bioluminescence-viability-assay, AssayMech:auramine-o-fluorescence-acid-fast-stain, AssayMech:auxanographic-carbohydrate-assimilation-assay, AssayMech:bath-cell-surface-hydrophobicity-assay, AssayMech:bile-solubility-deoxycholate-assay, AssayMech:biolog-phenotype-microarray-assay, AssayMech:blood-agar-hemolysis-assay, AssayMech:broth-microdilution-mic-assay, AssayMech:camp-synergistic-hemolysis-assay, AssayMech:carbohydrate-fermentation-durham-assay, AssayMech:catalase-h2o2-slide-assay, AssayMech:checkerboard-antimicrobial-interaction-assay, AssayMech:christensen-urea-agar-urease-assay, AssayMech:chrome-azurol-s-siderophore-assay, AssayMech:cmc-congo-red-cellulase-assay, AssayMech:crystal-violet-microtiter-biofilm-assay, AssayMech:dnase-agar-hydrolysis-assay, AssayMech:double-agar-overlay-phage-plaque-assay, AssayMech:drop-collapse-biosurfactant-assay, AssayMech:emulsification-index-e24-biosurfactant-assay, AssayMech:esculin-hydrolysis-spot-assay, AssayMech:ethanol-stress-tolerance-assay, AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay, AssayMech:gelatin-liquefaction-hydrolysis-assay, AssayMech:gram-stain-microscopy, AssayMech:heavy-metal-mic-tolerance-assay, AssayMech:hippurate-hydrolysis-ninhydrin-assay, AssayMech:hugh-leifson-of-assay, AssayMech:hydrostatic-pressure-growth-assay, AssayMech:hyperosmotic-glucose-tolerance-assay, AssayMech:india-ink-capsule-stain, AssayMech:inorganic-phosphate-solubilization-assay, AssayMech:kirby-bauer-disk-diffusion-assay, AssayMech:koh-string-gram-type-assay, AssayMech:kovacs-reagent-indole-assay, AssayMech:lead-acetate-h2s-production-assay, AssayMech:live-dead-syto9-pi-membrane-integrity-assay, AssayMech:macconkey-lactose-differential-agar-assay, AssayMech:mannitol-salt-agar-assay, AssayMech:methyl-red-broth-assay, AssayMech:moeller-ornithine-decarboxylase-assay, AssayMech:most-probable-number-microplate-assay, AssayMech:nacl-salinity-growth-tolerance-assay, AssayMech:negative-stain-tem-flagellar-morphology, AssayMech:nessler-ammonia-production-assay, AssayMech:nitrate-reduction-broth-assay, AssayMech:oil-spreading-biosurfactant-assay, AssayMech:onpg-beta-galactosidase-assay, AssayMech:optical-density-od600-growth-assay, AssayMech:oxidase-tmpd-filter-paper-assay, AssayMech:pectinase-iodine-plate-assay, AssayMech:ph-growth-range-assay, AssayMech:picric-acid-hcn-production-assay, AssayMech:polygalacturonase-dns-reducing-sugar-assay, AssayMech:resazurin-microplate-viability-assay, AssayMech:salkowski-colorimetric-iaa-assay, AssayMech:schaeffer-fulton-endospore-stain, AssayMech:sem-cell-and-colony-morphometry, AssayMech:semisolid-agar-oxygen-requirement-assay, AssayMech:sim-semisolid-agar-motility-assay, AssayMech:simmons-citrate-utilization-assay, AssayMech:skim-milk-casein-hydrolysis-assay, AssayMech:soft-agar-swarming-motility-assay, AssayMech:starch-hydrolysis-iodine-assay, AssayMech:sudan-black-b-phb-granule-stain, AssayMech:temperature-growth-range-assay, AssayMech:tributyrin-lipase-hydrolysis-assay, AssayMech:triple-sugar-iron-agar-assay, AssayMech:tube-coagulase-plasma-assay, AssayMech:uv-radiation-cfu-survival-assay, AssayMech:viable-plate-count-cfu-assay, AssayMech:voges-proskauer-barritt-assay, AssayMech:water-activity-growth-tolerance-assay, AssayMech:ziehl-neelsen-acid-fast-stain, selection:METPO:1000531, selection:METPO:1000532, selection:METPO:1000533, selection:METPO:1000601, selection:METPO:1000613, selection:METPO:1000629, selection:METPO:1000666, selection:METPO:1000697, selection:METPO:1000698, selection:METPO:1000699, selection:METPO:1000700, selection:METPO:1000701, selection:METPO:1000702, selection:METPO:1000703, selection:METPO:1000870, selection:METPO:1000871, selection:METPO:1000872, selection:METPO:1000881, selection:METPO:1000882, selection:METPO:1003000, selection:METPO:1003021, selection:METPO:1005010, selection:METPO:1005011, selection:METPO:1005012, selection:METPO:1005013, selection:METPO:1005014, selection:METPO:1005015, selection:METPO:1005016, selection:METPO:1005017, selection:METPO:1005018, selection:METPO:1005025, selection:METPO:1005026, selection:METPO:1005027, selection:METPO:1005039, selection:METPO:1007005, selection:METPO:1007062, selection:METPO:1007070, selection:METPO:1007072, selection:METPO:1007073, selection:METPO:1007074, selection:METPO:1007076, selection:METPO:1007077, selection:METPO:1007080, selection:METPO:1007081, selection:METPO:1007082, selection:METPO:1007083, selection:METPO:1007084, selection:METPO:1007085, selection:METPO:1007086, selection:METPO:1007087, selection:METPO:1007088, selection:METPO:1007089, selection:METPO:1007090, selection:METPO:1007091, selection:METPO:1007092, selection:METPO:2000003, selection:METPO:2000004, selection:METPO:2000005, selection:METPO:2000006, selection:METPO:2000011, selection:METPO:2000012, selection:METPO:2000013, selection:METPO:2000016, selection:METPO:2000017, selection:METPO:2000019, selection:METPO:2000064, selection:METPO:2000065, selection:METPO:2000202, selection:METPO:2000210, selection:METPO:2000302, selection:METPO:2000517.

Adversarial review closed symmetric seed_ids, operational controls binding, declared secondary_references, top-level cmm_targets, html:#/xlsx: regex, and orphan-catalogue checks (21/21 in-memory mutations blocked; 6/6 fresh-process mutation proofs killed), while all 29 original baseline files, prior review bundle, and 22 governed artifacts remain untouched.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries

- retain: AssayMech:catalase-h2o2-slide-assay, AssayMech:oxidase-tmpd-filter-paper-assay, AssayMech:christensen-urea-agar-urease-assay, AssayMech:kovacs-reagent-indole-assay, AssayMech:methyl-red-broth-assay, AssayMech:voges-proskauer-barritt-assay. Each operational assay provides a sourced reagent/readout protocol distinct from its pre-existing ONTOLOGY_ASSAY_CONCEPT counterpart (catalase-test, oxidase-test, urease-test, indole-test, methyl-red-test, voges-proskauer-test).
- retain: AssayMech:sem-cell-and-colony-morphometry, AssayMech:agar-colony-morphology-pigmentation-assay. Completed split remediated from initial review: sem-cell-and-colony-morphometry is narrowed strictly to SEM cellular morphometry (um; METPO:1000666/1000881/1000882, retaining its stable minted slug) while agar-colony-morphology-pigmentation-assay captures naked-eye solid-agar colony morphology and pigmentation (METPO:1007062/1003021).
- retain: AssayMech:pectinase-iodine-plate-assay, AssayMech:polygalacturonase-dns-reducing-sugar-assay. Completed split remediated from initial review: pectinase-iodine-plate-assay covers primary citrus-pectin Lugol's iodine agar screening (PI = Dh/Dc, substrate disappearance), whereas polygalacturonase-dns-reducing-sugar-assay covers secondary liquid polygalacturonic-acid DNS spectrophotometry (U/mL, product release with heat-inactivated control).
- retain: AssayMech:semisolid-agar-oxygen-requirement-assay, AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay. Distinct operational scopes after removing METPO:1000601 from the pharmacopoeial FTM/CASO direct-inoculation sterility growth screen; semisolid 0.6% nutrient agar classifies isolate oxygen preference via vertical growth zone.
- retain: AssayMech:gram-stain-microscopy, AssayMech:koh-string-gram-type-assay, AssayMech:ziehl-neelsen-acid-fast-stain, AssayMech:auramine-o-fluorescence-acid-fast-stain. Non-overlapping staining and cell-envelope modalities: four-step crystal-violet/safranin microscopy vs microscopy-free 3% KOH alkaline lysis string test; brightfield 100x oil carbol-fuchsin Ziehl-Neelsen vs 40x dry LED fluorescence auramine microscopy.
- retain: AssayMech:sim-semisolid-agar-motility-assay, AssayMech:soft-agar-swarming-motility-assay. Distinct motility endpoints: qualitative 3D stab swimming diffusion in 0.35% SIM agar vs quantitative 2D surface-swarming radial kinetics (mm, mm/h) on 0.4% soft agar.
- retain: AssayMech:hugh-leifson-of-assay, AssayMech:carbohydrate-fermentation-durham-assay, AssayMech:auxanographic-carbohydrate-assimilation-assay, AssayMech:triple-sugar-iron-agar-assay, AssayMech:macconkey-lactose-differential-agar-assay, AssayMech:mannitol-salt-agar-assay, AssayMech:onpg-beta-galactosidase-assay. Each assay discriminates distinct metabolic/selective axes: paired open/oil-sealed O-F, Durham fermentation gas, aerobic sole-carbon assimilation, TSI multi-sugar/H2S/gas, MacConkey bile-salt lactose differentiation, MSA halotolerance/mannitol fermentation, and enzymatic ONPG cleavage (U/mL).
- retain: AssayMech:water-activity-growth-tolerance-assay, AssayMech:hyperosmotic-glucose-tolerance-assay, AssayMech:nacl-salinity-growth-tolerance-assay. Distinct osmotic/salinity stressors and readouts: instrumentally verified steady-state glycerol-agar aw (mm/day), severe 60-80% w/w glucose broth dry mass (mg), and ionic NaCl salinity OD600 gradient (% w/v).
- retain: AssayMech:oil-spreading-biosurfactant-assay, AssayMech:drop-collapse-biosurfactant-assay, AssayMech:emulsification-index-e24-biosurfactant-assay, AssayMech:bath-cell-surface-hydrophobicity-assay. Distinct interfacial phenomena and sensitivities: oil-film clearing diameter, qualitative microplate droplet collapse, 24 h emulsion stability E24 (%), and whole-cell hydrocarbon partitioning %BATH at 400 nm.
- retain: AssayMech:optical-density-od600-growth-assay, AssayMech:viable-plate-count-cfu-assay, AssayMech:most-probable-number-microplate-assay, AssayMech:live-dead-syto9-pi-membrane-integrity-assay, AssayMech:resazurin-microplate-viability-assay, AssayMech:atp-bioluminescence-viability-assay, AssayMech:double-agar-overlay-phage-plaque-assay. Fundamentally distinct biological endpoints: bulk optical turbidity (live+dead), culturable agar CFU, extinction-dilution MPN, membrane permeability fluorescence, metabolic redox resorufin RFU, total cellular+extracellular ATP RLU, and lytic phage PFU/mL.
- retain: AssayMech:kirby-bauer-disk-diffusion-assay, AssayMech:broth-microdilution-mic-assay, AssayMech:antimicrobial-time-kill-kinetic-assay, AssayMech:checkerboard-antimicrobial-interaction-assay. Distinct pharmacodynamic endpoints: agar diffusion inhibition diameter (mm), twofold broth MIC/MBC (ug/mL), time-resolved bactericidal kill rate psi (CFU/mL, h^-1), and 2D pairwise interaction matrix (% growth, Loewe/Bliss).

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| src-acs2020 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7644846/; PMCID PMC7644846; DOI 10.3389/fmicb.2020.594868; projection curation/sources/acs2020.json | supports | Independently read raw PMC JATS XML (PMC7644846, 82403 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/acs2020.json. |
| src-akindolire2025 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12043392/; PMCID PMC12043392; DOI 10.1155/ijm/2208124; projection curation/sources/akindolire2025.json | supports | Independently read raw PMC JATS XML (PMC12043392, 135020 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/akindolire2025.json. |
| src-andersen2024 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11253283/; PMCID PMC11253283; DOI 10.1016/j.bioflm.2024.100207; projection curation/sources/andersen2024.json | supports | Independently read raw PMC JATS XML (PMC11253283, 62742 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/andersen2024.json. |
| src-aragosa2021 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8200220/; PMCID PMC8200220; DOI 10.3390/polym13111870; projection curation/sources/aragosa2021.json | supports | Independently read raw PMC JATS XML (PMC8200220, 101376 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/aragosa2021.json. |
| src-arroyo2017 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5493863/; PMCID PMC5493863; DOI 10.1186/s12879-017-2562-y; projection curation/sources/arroyo2017.json | supports | Independently read raw PMC JATS XML (PMC5493863, 55587 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/arroyo2017.json. |
| src-banting2016 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4984289/; PMCID PMC4984289; DOI 10.1128/AEM.00077-16; projection curation/sources/banting2016.json | supports | Independently read raw PMC JATS XML (PMC4984289, 207670 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/banting2016.json. |
| src-barham2026 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13609909/; PMCID PMC13609909; DOI 10.1099/ijsem.0.007296; projection curation/sources/barham2026.json | supports | Independently read raw PMC JATS XML (PMC13609909, 101743 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/barham2026.json. |
| src-bellio2021 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8563647/; PMCID PMC8563647; DOI 10.1016/j.mex.2021.101543; projection curation/sources/bellio2021.json | supports | Independently read raw PMC JATS XML (PMC8563647, 37594 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/bellio2021.json. |
| src-bitew2023 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10590766/; PMCID PMC10590766; DOI 10.1016/j.btre.2023.e00815; projection curation/sources/bitew2023.json | supports | Independently read raw PMC JATS XML (PMC10590766, 194546 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/bitew2023.json. |
| src-brito2020 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7793946/; PMCID PMC7793946; DOI 10.3389/fmicb.2020.588605; projection curation/sources/brito2020.json | supports | Independently read raw PMC JATS XML (PMC7793946, 253316 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/brito2020.json. |
| src-carrazcopalafox2018 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6318097/; PMCID PMC6318097; DOI 10.1016/j.mex.2018.01.004; projection curation/sources/carrazcopalafox2018.json | supports | Independently read raw PMC JATS XML (PMC6318097, 58778 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/carrazcopalafox2018.json. |
| src-chakma2025 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12674966/; PMCID PMC12674966; DOI 10.1111/1758-2229.70252; projection curation/sources/chakma2025.json | supports | Independently read raw PMC JATS XML (PMC12674966, 119333 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/chakma2025.json. |
| src-dai2020 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7385192/; PMCID PMC7385192; DOI 10.3389/fmicb.2020.01539; projection curation/sources/dai2020.json | supports | Independently read raw PMC JATS XML (PMC7385192, 116949 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/dai2020.json. |
| src-duranramirez2022 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8980526/; PMCID PMC8980526; DOI 10.3389/fcimb.2022.859093; projection curation/sources/duranramirez2022.json | supports | Independently read raw PMC JATS XML (PMC8980526, 139373 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/duranramirez2022.json. |
| src-dzodanu2019 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6481031/; PMCID PMC6481031; DOI 10.1155/2019/4091937; projection curation/sources/dzodanu2019.json | supports | Independently read raw PMC JATS XML (PMC6481031, 63118 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/dzodanu2019.json. |
| src-foerster2016 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5027106/; PMCID PMC5027106; DOI 10.1186/s12866-016-0838-9; projection curation/sources/foerster2016.json | supports | Independently read raw PMC JATS XML (PMC5027106, 104453 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/foerster2016.json. |
| src-fulweiler2015 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4428210/; PMCID PMC4428210; DOI 10.3389/fmicb.2015.00418; projection curation/sources/fulweiler2015.json | supports | Independently read raw PMC JATS XML (PMC4428210, 117924 bytes, license CC BY (version unstated; rights_note retained)) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/fulweiler2015.json. |
| src-guardadofierros2024 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11212217/; PMCID PMC11212217; DOI 10.3389/fpls.2024.1378079; projection curation/sources/guardadofierros2024.json | supports | Independently read raw PMC JATS XML (PMC11212217, 93598 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/guardadofierros2024.json. |
| src-gupta2022 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9096145/; PMCID PMC9096145; DOI 10.1016/j.xpro.2022.101368; projection curation/sources/gupta2022.json | supports | Independently read raw PMC JATS XML (PMC9096145, 199367 bytes, license CC-BY-NC-ND-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/gupta2022.json. |
| src-hamada2023 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10403818/; PMCID PMC10403818; DOI 10.1186/s12866-023-02941-7; projection curation/sources/hamada2023.json | supports | Independently read raw PMC JATS XML (PMC10403818, 140340 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/hamada2023.json. |
| src-hamed2020 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7710787/; PMCID PMC7710787; DOI 10.1186/s43141-020-00096-w; projection curation/sources/hamed2020.json | supports | Independently read raw PMC JATS XML (PMC7710787, 112903 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/hamed2020.json. |
| src-jui2024 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11293832/; PMCID PMC11293832; DOI 10.1099/acmi.0.000830.v4; projection curation/sources/jui2024.json | supports | Independently read raw PMC JATS XML (PMC11293832, 131579 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/jui2024.json. |
| src-keytimu2026 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13110482/; PMCID PMC13110482; DOI 10.14202/vetworld.2026.920-932; projection curation/sources/keytimu2026.json | supports | Independently read raw PMC JATS XML (PMC13110482, 126582 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/keytimu2026.json. |
| src-kostiuk2023 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10100763/; PMCID PMC10100763; DOI 10.1128/spectrum.04917-22; projection curation/sources/kostiuk2023.json | supports | Independently read raw PMC JATS XML (PMC10100763, 169817 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/kostiuk2023.json. |
| src-krongdang2017 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5415181/; PMCID PMC5415181; DOI 10.1371/journal.pone.0176831; projection curation/sources/krongdang2017.json | supports | Independently read raw PMC JATS XML (PMC5415181, 137541 bytes, license CC0-1.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/krongdang2017.json. |
| src-kuznetsova2026 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13834732/; PMCID PMC13834732; DOI 10.1155/ijm/9764944; projection curation/sources/kuznetsova2026.json | supports | Independently read raw PMC JATS XML (PMC13834732, 148235 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/kuznetsova2026.json. |
| src-lai2025 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12054153/; PMCID PMC12054153; DOI 10.1128/spectrum.03257-24; projection curation/sources/lai2025.json | supports | Independently read raw PMC JATS XML (PMC12054153, 149517 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/lai2025.json. |
| src-lallemand2016 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5175475/; PMCID PMC5175475; DOI 10.3389/fmicb.2016.02051; projection curation/sources/lallemand2016.json | supports | Independently read raw PMC JATS XML (PMC5175475, 79023 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/lallemand2016.json. |
| src-li2020 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7520987/; PMCID PMC7520987; DOI 10.1002/mbo3.1099; projection curation/sources/li2020.json | supports | Independently read raw PMC JATS XML (PMC7520987, 78444 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/li2020.json. |
| src-li2022 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9821173/; PMCID PMC9821173; DOI 10.3390/ijms24010724; projection curation/sources/li2022.json | supports | Independently read raw PMC JATS XML (PMC9821173, 234683 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/li2022.json. |
| src-liu2023 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10714938/; PMCID PMC10714938; DOI 10.1128/spectrum.01804-23; projection curation/sources/liu2023.json | supports | Independently read raw PMC JATS XML (PMC10714938, 140168 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/liu2023.json. |
| src-martini2013 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3688590/; PMCID PMC3688590; DOI 10.1371/journal.pone.0066580; projection curation/sources/martini2013.json | supports | Independently read raw PMC JATS XML (PMC3688590, 95676 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/martini2013.json. |
| src-matinmann2022 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9228097/; PMCID PMC9228097; DOI 10.3390/pharmaceutics14061242; projection curation/sources/matinmann2022.json | supports | Independently read raw PMC JATS XML (PMC9228097, 131279 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/matinmann2022.json. |
| src-mills2022 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8939351/; PMCID PMC8939351; DOI 10.1128/aem.02302-21; projection curation/sources/mills2022.json | supports | Independently read raw PMC JATS XML (PMC8939351, 163580 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/mills2022.json. |
| src-mira2022 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9562214/; PMCID PMC9562214; DOI 10.1371/journal.pone.0276040; projection curation/sources/mira2022.json | supports | Independently read raw PMC JATS XML (PMC9562214, 95215 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/mira2022.json. |
| src-mogrovejo2020 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7147505/; PMCID PMC7147505; DOI 10.3389/fmicb.2020.00570; projection curation/sources/mogrovejo2020.json | supports | Independently read raw PMC JATS XML (PMC7147505, 191345 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/mogrovejo2020.json. |
| src-najar2022 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9469766/; PMCID PMC9469766; DOI 10.3389/fmicb.2022.914037; projection curation/sources/najar2022.json | supports | Independently read raw PMC JATS XML (PMC9469766, 167674 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/najar2022.json. |
| src-natriashvili2025 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12719787/; PMCID PMC12719787; DOI 10.1016/j.isci.2025.114123; projection curation/sources/natriashvili2025.json | supports | Independently read raw PMC JATS XML (PMC12719787, 275763 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/natriashvili2025.json. |
| src-oluoch2025 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12417805/; PMCID PMC12417805; DOI 10.1002/mbo3.70058; projection curation/sources/oluoch2025.json | supports | Independently read raw PMC JATS XML (PMC12417805, 133096 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/oluoch2025.json. |
| src-perez2017 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5483449/; PMCID PMC5483449; DOI 10.3389/fmicb.2017.01173; projection curation/sources/perez2017.json | supports | Independently read raw PMC JATS XML (PMC5483449, 184717 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/perez2017.json. |
| src-plakar2025 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11714408/; PMCID PMC11714408; DOI 10.1016/j.heliyon.2024.e41126; projection curation/sources/plakar2025.json | supports | Independently read raw PMC JATS XML (PMC11714408, 140881 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/plakar2025.json. |
| src-pozo2024 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10904179/; PMCID PMC10904179; DOI 10.1016/j.mex.2024.102622; projection curation/sources/pozo2024.json | supports | Independently read raw PMC JATS XML (PMC10904179, 106067 bytes, license CC-BY-NC-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/pozo2024.json. |
| src-rahman2025 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12700380/; PMCID PMC12700380; DOI 10.1371/journal.pone.0333844; projection curation/sources/rahman2025.json | supports | Independently read raw PMC JATS XML (PMC12700380, 292116 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/rahman2025.json. |
| src-segers2016 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4988216/; PMCID PMC4988216; DOI 10.1128/AEM.00510-16; projection curation/sources/segers2016.json | supports | Independently read raw PMC JATS XML (PMC4988216, 111750 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/segers2016.json. |
| src-slotved2017 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5540920/; PMCID PMC5540920; DOI 10.1038/s41598-017-07772-x; projection curation/sources/slotved2017.json | supports | Independently read raw PMC JATS XML (PMC5540920, 77177 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/slotved2017.json. |
| src-stiefel2015 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4337318/; PMCID PMC4337318; DOI 10.1186/s12866-015-0376-x; projection curation/sources/stiefel2015.json | supports | Independently read raw PMC JATS XML (PMC4337318, 75431 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/stiefel2015.json. |
| src-thirumala2022 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9834081/; PMCID PMC9834081; DOI 10.3934/microbiol.2022031; projection curation/sources/thirumala2022.json | supports | Independently read raw PMC JATS XML (PMC9834081, 66016 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/thirumala2022.json. |
| src-tyc2016 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5199036/; PMCID PMC5199036; DOI 10.1371/journal.pone.0169090; projection curation/sources/tyc2016.json | supports | Independently read raw PMC JATS XML (PMC5199036, 140170 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/tyc2016.json. |
| src-vaas2012 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3334903/; PMCID PMC3334903; DOI 10.1371/journal.pone.0034846; projection curation/sources/vaas2012.json | supports | Independently read raw PMC JATS XML (PMC3334903, 180490 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/vaas2012.json. |
| src-vinodhini2025 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12417121/; PMCID PMC12417121; DOI 10.3389/fmicb.2025.1643774; projection curation/sources/vinodhini2025.json | supports | Independently read raw PMC JATS XML (PMC12417121, 128950 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/vinodhini2025.json. |
| src-weitzel2021 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8312684/; PMCID PMC8312684; DOI 10.3389/fmicb.2021.693066; projection curation/sources/weitzel2021.json | supports | Independently read raw PMC JATS XML (PMC8312684, 153556 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/weitzel2021.json. |
| src-wu2025 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12654729/; PMCID PMC12654729; DOI 10.3390/microorganisms13112437; projection curation/sources/wu2025.json | supports | Independently read raw PMC JATS XML (PMC12654729, 124279 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/wu2025.json. |
| src-yangzom2019 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6771325/; PMCID PMC6771325; DOI 10.4103/JLP.JLP_5_19; projection curation/sources/yangzom2019.json | supports | Independently read raw PMC JATS XML (PMC6771325, 81247 bytes, license CC-BY-NC-SA-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/yangzom2019.json. |
| metpo-METPO-1000531 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1105 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000531 (pH phenotype with numerical limits, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000532 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1106 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000532 (salinity phenotype with numerical limits, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000533 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1107 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000533 (temperature phenotype with numerical limits, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000601 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1111 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000601 (oxygen preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000613 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1123 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000613 (temperature preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000629 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1139 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000629 (halophily preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000666 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1176 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000666 (cell shape, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000697 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1207 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000697 (gram stain, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000698 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1208 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000698 (gram positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000699 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1209 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000699 (gram negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000700 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1210 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000700 (gram variable, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000701 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1211 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000701 (motility, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000702 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1212 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000702 (motile, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000703 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1213 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000703 (non motile, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000870 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1290 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000870 (sporulation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000871 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1291 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000871 (spore forming, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000872 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1292 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000872 (non-spore forming, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000881 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1293 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000881 (cell length, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000882 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1294 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000882 (cell width, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1003000 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1373 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1003000 (pH growth preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1003021 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1383 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1003021 (pigmentation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1005010 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1400 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005010 (indole test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED). |
| metpo-METPO-1005011 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1401 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005011 (indole test positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1005012 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1402 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005012 (indole test negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1005013 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1403 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005013 (methyl red test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED). |
| metpo-METPO-1005014 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1404 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005014 (methyl red test positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1005015 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1405 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005015 (methyl red test negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1005016 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1406 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005016 (Voges-Proskauer test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED). |
| metpo-METPO-1005017 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1407 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005017 (Voges-Proskauer test positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1005018 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1408 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005018 (Voges-Proskauer test negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1005025 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1410 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005025 (hemolysis, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1005026 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1411 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005026 (hemolytic, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1005027 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1412 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005027 (non-hemolytic, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1005039 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1421 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005039 (nitrogen fixation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1007005 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1423 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007005 (flagellar arrangement, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1007062 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1425 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007062 (colony morphology, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1007070 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1433 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007070 (pressure tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1007072 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1435 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007072 (radiation tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1007073 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1436 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007073 (osmotic tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1007074 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1437 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007074 (metal tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1007076 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1438 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007076 (capsule presence, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1007077 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1439 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007077 (biofilm formation capability, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1007080 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1440 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007080 (catalase test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED). |
| metpo-METPO-1007081 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1441 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007081 (oxidase test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED). |
| metpo-METPO-1007082 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1442 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007082 (urease test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED). |
| metpo-METPO-1007083 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1443 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007083 (catalase positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1007084 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1444 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007084 (catalase negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1007085 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1445 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007085 (oxidase positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1007086 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1446 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007086 (oxidase negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1007087 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1447 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007087 (urease positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1007088 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1448 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007088 (urease negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1007089 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1449 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007089 (coagulase activity, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1007090 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1450 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007090 (coagulase positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1007091 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1451 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007091 (coagulase negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1007092 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1452 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007092 (xerophilic phenotype, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-2000003 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1458 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000003 (builds acid from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000004 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1459 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000004 (builds base from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000005 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1460 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000005 (builds gas from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000006 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1461 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000006 (uses as carbon source, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000011 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1466 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000011 (ferments, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000012 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1467 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000012 (uses for growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000013 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1468 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000013 (hydrolyzes, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000016 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1471 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000016 (oxidizes, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000017 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1472 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000017 (reduces, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000019 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1474 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000019 (uses for respiration, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000064 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1513 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000064 (tolerates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000065 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1514 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000065 (does not tolerate, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000202 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1522 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000202 (produces, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000210 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1530 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000210 (accumulates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000302 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1561 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000302 (shows activity of, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000517 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1579 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000517 (grows in, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| native-gate-97c58ad | just check; ruff + assaymech validate + assaymech.seed_audit + pytest -q | supports | Full native gate passed at commit 97c58ad (exit 0): ruff passed, assaymech validate passed 87 records, seed_audit returned records=87, metpo_role_rows=71, sources=62, cmm_links=4, and pytest passed 298 tests (3 skipped). |
| vendored-and-template-gates | just check-vendored; just check-template; scripts/.vendored_canon_ref; workflow/mech-template.json | supports | All 22 governed artifacts matched the pinned claw revision (exit 0), and template/workflow profile checks returned status=current and Workflow profile valid (exit 0). |
| site-build-check-97c58ad | just build-site; just check-site; build/site/ | supports | Static catalogue built cleanly from commit 97c58ad and passed check-site (87 records, 88 pages, valid bound hashes and local links). |
| audit-mutation-proofs | src/assaymech/seed_audit.py; tests/test_seed_evidence.py; run_remediation_mutation_proof.py + 21 in-memory adversarial mutations | supports | All 21 adversarial in-memory mutations across symmetric seed_ids, operational controls, undeclared secondary studies, top-level cmm_targets, html:#/xlsx: regexes, and orphan catalogue entries were blocked; 6/6 fresh-process mutation proofs failed without their guards. |
| rights-and-immutability-audit | LICENSE-DATA; curation/source-catalogue.json; docs/seed-provenance.md; 62 sources; 29 immutable baseline files; 140 history sidecars | supports | All 53 raw XML &lt;permissions&gt; blocks matched recorded SPDX licenses or unversioned CC-BY rights_note (48 CC-BY-4.0, 1 CC0-1.0, 1 CC-BY-NC-4.0, 1 CC-BY-NC-SA-4.0, 1 CC-BY-NC-ND-4.0, 1 unversioned CC BY omitted), zero verbatim paywalled copying, all 62 projection_sha256 exact, all 140 append-only history sidecars valid, and all 29 original baseline files plus prior review bundle byte-exact unchanged. |
| metpo-class-census | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes (all 291 non-deprecated classes) | supports | Exhaustive scan of all 291 non-deprecated classes in pinned metpo.json confirmed zero additional missed ASSAY_IDENTITY classes and confirmed absence of active METPO classes for all 6 ungrounded operational assays (acid-fast ZN/Auramine O, BATH, bile solubility, SYTO 9/PI, ATP, phage plaque, inorganic Pi solubilization). |

## Limits And Additional Notes

- Full coverage applies to the 149 explicitly declared targets (78 microbiology operational assays + 71 METPO inventory rows) at commit 97c58ad, not every assay published in microbiology or every term in METPO.
- Operational assay records capture specific primary-study methods and stated limitations rather than independently reproduced inter-laboratory performance, universal detection limits, or organism-level test outcomes.
- External supplementary files and secondary cited standards (e.g., CLSI M02/M07/M45/M100, EUCAST, Ph. Eur. 2.6.1, Wang et al. 1997, Murphy &amp; Riley 1958, bioMerieux inserts, Biolog user guides) were not fetched beyond what appears in the 53 retained primary PMC JATS XML articles; deferred parameters remain explicit protocol_parameters research gaps.
- Several primary sources contain internal discrepancies (e.g., PMC6318097 mm vs cm halo units; PMC8200220 Sudan Black B 30% vs 0.3 mg/100 mL and pH 7 vs 12; PMC9469766 Methods vs Table 3 metal ranges and invalid Table 4 EC50s; PMC11293832 missing oil-spreading unit and Petrol/Kerosene Table 2 swap; PMC10590766 72 h vs 48 h and 4 ug/L phenol red; PMC12417805 agar 1.8 and Sec 3.2.1 vs Table A1 diameters); each is preserved explicitly without silent reconciliation.
- Inside the read-only sandbox, the four independent subagents could not invoke git against the parent worktree .git directory outside the workspace or fetch GitHub over the network; they inspected exact working-tree bytes verified via SHA-256 against curation/source-catalogue.json, while git commit provenance and live just check/check-vendored/check-template/build-site gates were executed at commit 97c58ad.
- All 53 cited primary XML files are durably imported into the local private literature store (/Users/marcin/Literature via literature ingest, exit 2) and retained in gitignored .temp/agy-20261210-microbio/xml/, while Google Drive synchronization failed in the current session (literature sync exit 1; publication pending retry).
- Hosted GitHub CI and final merge authorization remain separate release gates; this review does not merge the branch or promote record status.
- Initial cohort commit a74cd45 (76 new microbiology operational assays, 72 METPO rows) underwent full four-shard independent adversarial review, which confirmed 14 distinct major findings and 24 minor findings across records, projections, category boundaries, and seed_audit.py.
- Remediation commit db648d4 resolved all confirmed findings via 44 assaymech new-history EDIT transactions, 2 split CREATE transactions (agar-colony-morphology-pigmentation-assay and polygalacturonase-dns-reducing-sugar-assay), removal of unsupported METPO:2000601 (71 METPO rows), and 6 seed_audit.py hardening closures with 6/6 fresh-process mutation proofs.
- Independent re-review of db648d4 verified all major findings resolved and caught residual minor projection-key ('curator_facts' vs 'facts') and wording notes; final polish commit 97c58ad resolved every residual note via 9 EDIT transactions and projection normalization, after which all four independent reviewers signed off with zero open findings.
- No previous structured scientific review is modified or superseded; 20261109T025518Z-independent-initial-assay-seed remains byte-for-byte intact.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T074202Z-independent-microbio-assay-cohort
kind: batch
repository: CultureBotAI/AssayMech
title: Independent adversarial scientific review of the 78-assay microbiology characterization
  cohort and 71-row METPO inventory
started_at: '2026-12-10T06:58:00Z'
finished_at: '2026-12-10T07:42:02Z'
reviewer:
  identity: Independent four-agent read-only adversarial review panel (Gemini 4 Neon)
  kind: agent
  model: Gemini 4 Neon
  independence: independent
  independence_basis: Four isolated fresh-context read-only subagent reviewers (Shards
    1-3 auditing all 78 operational microbiology assay records against raw PMC JATS
    XMLs and pinned METPO; Shard 4 auditing all 71 METPO inventory rows, 62 source
    projections/digests/licenses, corpus-wide boundaries, seed_audit.py, and baseline/governed
    immutability) did not author or edit any assay records, source projections, or
    code. They audited initial commit a74cd45 (raising confirmed major and minor findings),
    independently re-reviewed remediated commit db648d4, and signed off on commit
    97c58ad with zero remaining open findings. The curation coordinator compiled this
    validated review YAML verbatim from their signed-off reports and executed repository
    verification gates.
skill: .agents/skills/curate-assay/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: 'All 78 newly curated operational microbiology characterization assays (including
  2 records split out during review remediation: agar-colony-morphology-pigmentation-assay
  and polygalacturonase-dns-reducing-sugar-assay) and all 71 rows of curation/metpo-role-inventory.json
  were independently audited against raw PMC JATS XMLs and pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f.
  All major and minor findings raised at commits a74cd45 and db648d4 — including 14
  major record/grounding/audit findings, 24 minor findings, two assay splits, six
  seed_audit.py hardening closures, and projection key normalization — were verified
  resolved at commit 97c58ad with zero unresolved findings, 87/87 valid records, 298
  passing tests, 6/6 fresh-process mutation proofs killed, valid static site (88 pages),
  and untouched baseline and governed artifacts.'
source:
  git_revision: 97c58adf26cb31619cc8701dfed62d2c4612f0f7
  state: git_commit
  inputs:
  - path: LICENSE-DATA
    sha256: e2a1ca670b68b2aed17d23a530ac94bee62a033814973443be042abf128aeeab
    role: context
  - path: README.md
    sha256: 85cd58794106d937dce6d291c8365eeaf48b8f2b84bfcc940d3a3c26c25e7aea
    role: context
  - path: curation/metpo-role-inventory.json
    sha256: 3b4521fab9c3822cb2bb7ee0e15ebe8c13a5ffb022abe19928cbbff13e66e902
    role: target
  - path: curation/seed-selection.json
    sha256: b75293fd0065aacfab4f471e796a73b6794fa3f20e92bc0d967c18be3798aaf8
    role: context
  - path: curation/source-catalogue.json
    sha256: 18943eb09a39b2fc0cca3da1189b4237357623c9cc2b77d72b75cea713b7634e
    role: context
  - path: curation/sources/acs2020.json
    sha256: 3dea8de54f34bf6d4c71cb7ab1abdbd434c28917762e37e9de709858d2125eec
    role: context
  - path: curation/sources/akindolire2025.json
    sha256: 8807dbc4af7582c7d9321c0759f9c9c665a51ce8b57f202057ef76f4dd0e9572
    role: context
  - path: curation/sources/andersen2024.json
    sha256: 5c8d9487276373f75f76a9f3122259fb40598fb1fc2e6c237b2ba82be55375e7
    role: context
  - path: curation/sources/aragosa2021.json
    sha256: 1fe2d90bdd746066bda6e15c3c533269443d06250cfcf95fda1535b5bebfafc8
    role: context
  - path: curation/sources/arroyo2017.json
    sha256: b6a836c72e2bd2138a8b18fffe5e0c814f19da7a8505891c8e69b3410ead6fff
    role: context
  - path: curation/sources/banting2016.json
    sha256: b1f0089b55c59f0458eb58cc00af64892c8071de1cdc5a0fa6fd8e1bb857ec04
    role: context
  - path: curation/sources/barham2026.json
    sha256: 63cd4d0b702e60a8c9572b7224e323d8ddd1d75869cbc60fee69584dbd34e7cb
    role: context
  - path: curation/sources/bellio2021.json
    sha256: fa6a8b601a4d9101d62dbb9ce912621691d36f80db3008b0e7b73f6ca033cb4f
    role: context
  - path: curation/sources/bitew2023.json
    sha256: 637844704ab3a8ae4f529faf973871156fcf0d1708974c1f74fa1055a2908e8f
    role: context
  - path: curation/sources/brito2020.json
    sha256: 7f4cb4ade66dcf74239b63853012c7020c7ae077f4fb3da0ba396f7dca546787
    role: context
  - path: curation/sources/carrazcopalafox2018.json
    sha256: 73cec0b9247a11b3057e191a90d91a9b4fb6f10597623e89e1b06714f45630ca
    role: context
  - path: curation/sources/chakma2025.json
    sha256: 497f68221cafa2978a3e4c5516fee383079a015d087d27b537c6aa696bc1ae95
    role: context
  - path: curation/sources/cmm-bismuth.json
    sha256: b4003813be7ab2cc6ce4ee50e3cdd5e559629de562ddedd386330fc47ee0e745
    role: context
  - path: curation/sources/cmm-ferrihydrite.json
    sha256: 86a3b386236c3c69711d68d8b3a51ee215a9926c0a0cc17b626710bb845673c5
    role: context
  - path: curation/sources/cmm-iron.json
    sha256: 5804ac25875e1132c98c84d01b1d201cab6f3d526060f43f2cacf48c345fa9cc
    role: context
  - path: curation/sources/cmm-neodymium.json
    sha256: 0ae1e3f8bc6f48886edd41f6d32a59e8a5a5061f5531abae65fdfc8df76c4b23
    role: context
  - path: curation/sources/dai2020.json
    sha256: 819de8918411858c536739cda009d012837eff63eebc30172de0dcb043a24c61
    role: context
  - path: curation/sources/dodge2005.json
    sha256: 04c71e3ebe2a26f3fde9a06e7412a48cefac17efd5a525a7d6acbd96f4f9d5e1
    role: context
  - path: curation/sources/duranramirez2022.json
    sha256: e81be6dc8587c3e05180ad01f018faf9b6d2de3491055d1162add2f1ec9e656d
    role: context
  - path: curation/sources/dzodanu2019.json
    sha256: 6471754ec7e526a258a2eba8495eb5a648b29d3baf300c19afcd3237ffc01d68
    role: context
  - path: curation/sources/foerster2016.json
    sha256: 8a9b41ec8411397442e7514b21baff7d8418a459ef00e9eadf055be4da08b6c9
    role: context
  - path: curation/sources/fulweiler2015.json
    sha256: 9aad79bdaaa4382c7e00691e4926ac0d90b740e492a6054a3f9cb9fc8089320c
    role: context
  - path: curation/sources/guardadofierros2024.json
    sha256: 6fda0b479266735d5bade4ac76fbb01d282cdf1bf7ca9251c2ae967fc451f76b
    role: context
  - path: curation/sources/gupta2022.json
    sha256: 36e0e5c4fa63fc4ed3f25a2927cf0694a9ab2c6072f95695e6543202f5b7d9fb
    role: context
  - path: curation/sources/hamada2023.json
    sha256: 1e38c5ad5fe0ba5e5d921140576cc26f595afa5f3d8aac492d6aa051266ed3d5
    role: context
  - path: curation/sources/hamed2020.json
    sha256: 3e981702667a5c144b2eae095e30ac80217816435957055fbbda09fb1ae975ec
    role: context
  - path: curation/sources/jui2024.json
    sha256: a63bcf0e7314498139c3494a1348f1816e5793fa46e31052f6ef8095fa34f83c
    role: context
  - path: curation/sources/keytimu2026.json
    sha256: 25289024a029e0de4c9936230aac4151d02d1e1d094da98577e077da18acaaf4
    role: context
  - path: curation/sources/kostiuk2023.json
    sha256: dedee26446a45164af4230462b187345bfecc1cb7c44a0a1c6709e62c19feb09
    role: context
  - path: curation/sources/krongdang2017.json
    sha256: 74917fb45b8a09d3594c9a1432db9a3a8dd58bdf950c649fe0ee113338b0b0cb
    role: context
  - path: curation/sources/kuznetsova2026.json
    sha256: 6d4318983562dcebb84bc1ad44852e63cd61e127a2c9c3051155e8ae1288ba98
    role: context
  - path: curation/sources/lai2025.json
    sha256: e475cd20606740af8a5cf74bd37a9130a9c3c95edf977959f9a20872582b213a
    role: context
  - path: curation/sources/lallemand2016.json
    sha256: 57863786b12b996ca67c7b600ddffe249ff4982a4e4989e7b8164a37e1468d9b
    role: context
  - path: curation/sources/li2020.json
    sha256: 06bb9c77d5b5e8a79b957453ea95b7e6061d16544400ccd6a86894ab1f874533
    role: context
  - path: curation/sources/li2022.json
    sha256: e1d6a0977cfe6b92055392fdcb9261e25cb6e01d7b841b03ed7585912686679f
    role: context
  - path: curation/sources/liu2023.json
    sha256: c16b790e23e6a4c7115422c62f05dc239cdaad92e7d194484951aff64fabaeed
    role: context
  - path: curation/sources/marecos2025.json
    sha256: f0ecc12ffbb70c9b23007bf07e2039e4ac025cd3ceb9dde7b82025f6f837c3c6
    role: context
  - path: curation/sources/marecos2025_data4.json
    sha256: 7736628b88257cc7605eda334f683686dc34e5d3eb85165d49b0110c1cb1afba
    role: context
  - path: curation/sources/martini2013.json
    sha256: 0c6aceccd076daa9f3e0f6031898134b35b10dca1ce2a6f3c0e15265a2069706
    role: context
  - path: curation/sources/matinmann2022.json
    sha256: 8d63f43e4bc2f4d36b36e7bbe5d139e92c0af100e08b55ff54d73a2370be1b27
    role: context
  - path: curation/sources/metpo.json
    sha256: 3916e559c7a9d0b34860c8c54a1b5f30399e81f0a04dc8f4d1ba62f5636db53c
    role: context
  - path: curation/sources/mills2022.json
    sha256: f3bd7e408c9f8581395f21d682c12328537b11ba0560a83c8f6ce9c46187a3b4
    role: context
  - path: curation/sources/mira2022.json
    sha256: 9e2b45f1744a42d802cf4bc9eee939437388821a3f07082754d919204c3d64e6
    role: context
  - path: curation/sources/mogrovejo2020.json
    sha256: fa47382896aa8e29933e6fc30f8d2a38c3ec31e4531d2636aaa6c7a73cc04ae2
    role: context
  - path: curation/sources/najar2022.json
    sha256: 26154858ef137d51c30e3a75954898673be6b270ee6a96f9c603b46d3b3c217d
    role: context
  - path: curation/sources/natriashvili2025.json
    sha256: fe46a50bffd7cd8d69200e81b451d3934fc35237295a2fa7bb8ae8ee40bddc5d
    role: context
  - path: curation/sources/oluoch2025.json
    sha256: e752e0efd37d031121e0886bcd777a66d0854ad19ad89afac9f1206951e820a8
    role: context
  - path: curation/sources/perez2017.json
    sha256: 94f56b8c25c23fd547b7f31ad3c9c6fe2a17c64d9a2d465f93b5d087ea64aeea
    role: context
  - path: curation/sources/plakar2025.json
    sha256: c6fde0e7e1f090bc810006b66784f7604ac326680309b787d572c33d4162160a
    role: context
  - path: curation/sources/pozo2024.json
    sha256: c4af543e54a08fffb2c05610b16711c842ab278a998157aaedbd5b5aedc21204
    role: context
  - path: curation/sources/rahman2025.json
    sha256: 607a554320df806bcae550685d5bf70b4b215dfe30283cc405edbf15eeede469
    role: context
  - path: curation/sources/segers2016.json
    sha256: e85b89df8caab6c9d2f7200be82bf17d5914c6749b7948688b4b5d7a526a4bc9
    role: context
  - path: curation/sources/sklute2023.json
    sha256: f1ce356d0bb89d87a9f22c941c5f4c59bc73b06f7ed7c4dd16ad303992d6c18e
    role: context
  - path: curation/sources/slotved2017.json
    sha256: 8ac2ae6a1e95edbd92ec68b9e3e861835b22eeba9a676f7fc11f5054cbad1c48
    role: context
  - path: curation/sources/stiefel2015.json
    sha256: 6b7d6e6612bafb341342cbdd7ee23a5be7ec537c336d2e15f75ae9700d0c067a
    role: context
  - path: curation/sources/thirumala2022.json
    sha256: 9f39814fe64618139b2ee98a610963dcb025a5ad6d3a8ae190b6ec1adacfface
    role: context
  - path: curation/sources/tyc2016.json
    sha256: eb45462c6a492358f899406cd48b7364a0c0498b20288a11700fe5c5ceb25523
    role: context
  - path: curation/sources/vaas2012.json
    sha256: 53cf37a67daaf05b6f1ac641aa3da3a92d9fee5efdc78de650d3db272bf9baf7
    role: context
  - path: curation/sources/vinodhini2025.json
    sha256: d11f96439cfa9b31d7fa8d3572fc4dcc62e97a982fd7eac58509882280fd2932
    role: context
  - path: curation/sources/weitzel2021.json
    sha256: 4504997209ec4723284e176ee5b53d1088b9d87dc07dc59c5c30e5af0433a8ee
    role: context
  - path: curation/sources/wu2025.json
    sha256: 13c8a48bd42098184aac8f7a41867ac30d7a61cce31e658bed52f4558507e3e8
    role: context
  - path: curation/sources/yangzom2019.json
    sha256: d8265008ab43599132325ce4e663e45f9d385b1d32cc795af964387936b17228
    role: context
  - path: data/assays/acetylene-reduction-nitrogenase-assay.yaml
    sha256: 1b60b1effeed315afe1d06a7d63c490e245a3d4aab59db3d01c95f7a8aa64077
    role: target
  - path: data/assays/agar-colony-morphology-pigmentation-assay.yaml
    sha256: 874718136e97df75e351a66815c548f031d240392327f30d38d796a5e9e0285b
    role: target
  - path: data/assays/antimicrobial-time-kill-kinetic-assay.yaml
    sha256: 0b8eef01236f29c08f424b16b4d5100f07b256769c234444d211d8316332e99d
    role: target
  - path: data/assays/api-miniaturized-biochemical-panel-assay.yaml
    sha256: a5c904b2f74b8a23041f88f3057c9d626afd464684ae9a7792f5d448500dd403
    role: target
  - path: data/assays/atp-bioluminescence-viability-assay.yaml
    sha256: 01892c84059246adbd61d5e0aaa7893867739c6676f8554a236d8417e9dc1ab8
    role: target
  - path: data/assays/auramine-o-fluorescence-acid-fast-stain.yaml
    sha256: 28856cf6de6f52a65a5eb54c9cb0fbba242a3322ecb44bd17da7044d5a3e1375
    role: target
  - path: data/assays/auxanographic-carbohydrate-assimilation-assay.yaml
    sha256: f8bc3157166ce9e8b6864fcc40d5fc8582bd92ca4b4d507575710a0ba6a685ab
    role: target
  - path: data/assays/bath-cell-surface-hydrophobicity-assay.yaml
    sha256: a23a02287ff5da811cc895941dcf5c670785103d95553bd49d88205ee3db0d36
    role: target
  - path: data/assays/bile-solubility-deoxycholate-assay.yaml
    sha256: c4df12fcc97fe5d177bee1ece9cb3a16dcc94fe12e6aeed5a778f62b29269734
    role: target
  - path: data/assays/biolog-phenotype-microarray-assay.yaml
    sha256: 6f0af2da9d88a13ae30c1fbaf513a87d17d7cd9ea270c57adca378d6ab17387d
    role: target
  - path: data/assays/blood-agar-hemolysis-assay.yaml
    sha256: 7433c01de488fd05f04978bbbefafa64869ae8a4c174aba09c4382ce12ecdf15
    role: target
  - path: data/assays/broth-microdilution-mic-assay.yaml
    sha256: 9adebab1b1acccaefb3642fb1485a1e20384f02465bccce0d6caca93d0dcb40b
    role: target
  - path: data/assays/camp-synergistic-hemolysis-assay.yaml
    sha256: ac425073049f8b072c7c6240d7b1e29ade83b3dcc6e7ef200194cfaf94280991
    role: target
  - path: data/assays/carbohydrate-fermentation-durham-assay.yaml
    sha256: e1a1b359c364117d9b741680b6b4b417eef40b6500f5f77bc0d677ec23c9e529
    role: target
  - path: data/assays/catalase-h2o2-slide-assay.yaml
    sha256: 32872cd92f90450512434515a74de203ef3a7df227c9266e532e1db87cd7061c
    role: target
  - path: data/assays/checkerboard-antimicrobial-interaction-assay.yaml
    sha256: 2bdcc5242aa0d16f476de7b4fffc053f7816ce939cb1296abe4063b808e60cdd
    role: target
  - path: data/assays/christensen-urea-agar-urease-assay.yaml
    sha256: 536065c77c4a9b34fcb3474126acc89438b6b0302d2f85a42fd618d35beaa295
    role: target
  - path: data/assays/chrome-azurol-s-siderophore-assay.yaml
    sha256: 11d84956774a530630180b22faf6593c05e6df1fa83fa894d3412c5c8144c8f0
    role: target
  - path: data/assays/cmc-congo-red-cellulase-assay.yaml
    sha256: 35466553a7b7ddd1ff16c84a5b6e3d73730cdc972b07ef6c2765ba3605b297ab
    role: target
  - path: data/assays/crystal-violet-microtiter-biofilm-assay.yaml
    sha256: 3dac8816f6b67afff1a49b3a82ea345d4f2cb9051a1fd8be44f330b6c8ee2027
    role: target
  - path: data/assays/dnase-agar-hydrolysis-assay.yaml
    sha256: a26f886bbedc3f789f4d30e278a254f5fd0dd865a09c95f8df8fe8ee57c205e8
    role: target
  - path: data/assays/double-agar-overlay-phage-plaque-assay.yaml
    sha256: 3dc6483136f1c7efc8ac1614a1e615fe88e5ee134e6df2e24f605f3db5ee3aa6
    role: target
  - path: data/assays/drop-collapse-biosurfactant-assay.yaml
    sha256: 51684d8bf5c6ddd03351430365878d8803729c0dbecf48dac767c4278630a511
    role: target
  - path: data/assays/emulsification-index-e24-biosurfactant-assay.yaml
    sha256: 487635303a2f75bbeff7d8ee624d166d23aaa31d5ad7a4c5711ee54eb5099afb
    role: target
  - path: data/assays/esculin-hydrolysis-spot-assay.yaml
    sha256: 56e039bf0cd7c07c6a431498b8e999c8b32f63ce805a31aa7c4dea6fba7801d9
    role: target
  - path: data/assays/ethanol-stress-tolerance-assay.yaml
    sha256: 73cd23befcc7c9bf0ab8a8ebeac9e1dce7815b12f4ec3d9e0ae0aff0f67d9679
    role: target
  - path: data/assays/fluid-thioglycollate-aerobic-anaerobic-growth-assay.yaml
    sha256: afac33134d782ca6ca06410d64fd229d4fc54273892ebe79a9e3758831d19750
    role: target
  - path: data/assays/gelatin-liquefaction-hydrolysis-assay.yaml
    sha256: 6f12793385234c4e2abff9a7fdeb8e33066629f7743817e863de26191b0e489f
    role: target
  - path: data/assays/gram-stain-microscopy.yaml
    sha256: 7eb1d338e61b9aee7f30662d84e10300969fac087c288525f37785d6b074b0fa
    role: target
  - path: data/assays/heavy-metal-mic-tolerance-assay.yaml
    sha256: f05e7e2bab793cab326b0a03a2bf9e08a0c0c2d4a9b3c9b19c6eb6e272396a4a
    role: target
  - path: data/assays/hippurate-hydrolysis-ninhydrin-assay.yaml
    sha256: 62a954d6b8216188a7ba1f9cc8e49506088929a20eb627d1a119e1637287dd2e
    role: target
  - path: data/assays/hugh-leifson-of-assay.yaml
    sha256: 4993e4c4d13b15234e50f96bc54e4e4592b5fb206621619e474ae7e23a083da5
    role: target
  - path: data/assays/hydrostatic-pressure-growth-assay.yaml
    sha256: 2788dea3dc24d6160ca2510786c7aef87e1ecfa093d0a9f445cbaca53917c638
    role: target
  - path: data/assays/hyperosmotic-glucose-tolerance-assay.yaml
    sha256: 4b902563af38207562ac161c0f644dd913232496c4f5991e169fb25eb6167951
    role: target
  - path: data/assays/india-ink-capsule-stain.yaml
    sha256: 762927908d19695a86cfa1bcbdbf10c68e3a004cf0a143f7b7544dd814c5e4bf
    role: target
  - path: data/assays/inorganic-phosphate-solubilization-assay.yaml
    sha256: b817b81692a7bf70ae97a221021f06af0de97216cfa633dc836e2c6d65be09ce
    role: target
  - path: data/assays/kirby-bauer-disk-diffusion-assay.yaml
    sha256: 1e7b00383ad20961fb184feb2d384217d99030d4df0cd79ad6e11ea09118baea
    role: target
  - path: data/assays/koh-string-gram-type-assay.yaml
    sha256: 99a2cf98a2e61574757080eb7be2e4e5a06f0f5a03724a1fa90542de38628165
    role: target
  - path: data/assays/kovacs-reagent-indole-assay.yaml
    sha256: 2a3a64a8bf074fd3f179bd6c64d4822cb95dd8921468f21e696eed519007776f
    role: target
  - path: data/assays/lead-acetate-h2s-production-assay.yaml
    sha256: bd14c870937d680a554e70b7ba7221f13c5dd3a1dbe3cb57dc40414605a715fd
    role: target
  - path: data/assays/live-dead-syto9-pi-membrane-integrity-assay.yaml
    sha256: 07eae4175f9a348f36a17e35fa12dc38578ea2c32e9a07520891c474a2403c0d
    role: target
  - path: data/assays/macconkey-lactose-differential-agar-assay.yaml
    sha256: 7dca22e81b587ceab4236360c2b628876a1b4caa8fb22d5ba739f3b01652f278
    role: target
  - path: data/assays/mannitol-salt-agar-assay.yaml
    sha256: 984fcd57a349d6cfbaadb4788bb76755eefd91a0ea1d9e5a9e469798c072c6b2
    role: target
  - path: data/assays/methyl-red-broth-assay.yaml
    sha256: d5e19f7bc4fc29d38334aec234cf944df0ca91bb44f73198fa904a6dbf9a393f
    role: target
  - path: data/assays/moeller-ornithine-decarboxylase-assay.yaml
    sha256: c26dcec1471033b7de165422f3c47289330f7395fb160f96cd952378a61f7dd8
    role: target
  - path: data/assays/most-probable-number-microplate-assay.yaml
    sha256: 73aa23b5b96495bb761a82e85667efdfcd715b68cfd9f6a9d6f0a54e830edd83
    role: target
  - path: data/assays/nacl-salinity-growth-tolerance-assay.yaml
    sha256: e4a51d656b7aee987e3e7882763b27876be22e81322f80046e2a75a8674cecfa
    role: target
  - path: data/assays/negative-stain-tem-flagellar-morphology.yaml
    sha256: 9352bbb4a265b213ab287291346fcad715547c943bed8c036e566175941e9a4a
    role: target
  - path: data/assays/nessler-ammonia-production-assay.yaml
    sha256: 0bc7aade81b4aa6d8a18edd0e79780187f5dded8ce99e91e2ca14c8e6e7a2ae4
    role: target
  - path: data/assays/nitrate-reduction-broth-assay.yaml
    sha256: 2ef0a146141752fb583f1d07b7e2709711ddf3a007cfec2ea15f9f78d14213bf
    role: target
  - path: data/assays/oil-spreading-biosurfactant-assay.yaml
    sha256: 98dd0aa7c442f9e63f6528acb1e8ab5e94accbfdd43298e796c79dc1c91cd9b0
    role: target
  - path: data/assays/onpg-beta-galactosidase-assay.yaml
    sha256: 5a0f17dde3393daef95f5dbea808e0a87d513983b95950dd32cf3d9014c134c8
    role: target
  - path: data/assays/optical-density-od600-growth-assay.yaml
    sha256: 24b69d8162462c9117180dd3e74684e14c3b42fc25e52b1b349ea5f6fa2a4031
    role: target
  - path: data/assays/oxidase-tmpd-filter-paper-assay.yaml
    sha256: 24cddc3b7a3de2a4a92f68ea2ecc6603894c797f0f515740cecad49ac5f041b0
    role: target
  - path: data/assays/pectinase-iodine-plate-assay.yaml
    sha256: 81a8907ee2bd93d7eb9fa2f88d65afe9b642e0f3cff2aa9e1215fef44accae66
    role: target
  - path: data/assays/ph-growth-range-assay.yaml
    sha256: 24d3010550399f35f01db76041a41b79efeacb7562e8e6b970cdade28145b621
    role: target
  - path: data/assays/picric-acid-hcn-production-assay.yaml
    sha256: a8f0436ac68935aba5a7b1a8361df19e931c03ce5005cfb23da1ef20cff13e08
    role: target
  - path: data/assays/polygalacturonase-dns-reducing-sugar-assay.yaml
    sha256: fce5e96c1ec3f178522548747c16276352af86da5053c3a04db68a3322686588
    role: target
  - path: data/assays/resazurin-microplate-viability-assay.yaml
    sha256: f337249bc02a079065877e2f898233d5b517d0d63f15da308604b78e29c25b5c
    role: target
  - path: data/assays/salkowski-colorimetric-iaa-assay.yaml
    sha256: ea1188c8ec0fa962518a31cfdb54928516b1a5f8145edb4cd9047c66a4fbaac5
    role: target
  - path: data/assays/schaeffer-fulton-endospore-stain.yaml
    sha256: 053c9dd0a1b6e33183481b389ec5b625ffe6d6c10ea60fa4b9ac1738252c3225
    role: target
  - path: data/assays/sem-cell-and-colony-morphometry.yaml
    sha256: 781babf23405c1a69b0a2ab11ee01f78a6dd9c51c24cc644220ce63efa43154f
    role: target
  - path: data/assays/semisolid-agar-oxygen-requirement-assay.yaml
    sha256: d05045c23dc642c88c92d2e0f90f1d4fba3956ade8f78a34138a186e669c494d
    role: target
  - path: data/assays/sim-semisolid-agar-motility-assay.yaml
    sha256: 1d50db1f4dd9fb92649fe689fe94536bc318149a57fec979329b58be1d97f6d3
    role: target
  - path: data/assays/simmons-citrate-utilization-assay.yaml
    sha256: 0ae3f488e1a4fbd48b4315f92baf78b68b50394abb1aea2074879b1a1c3956d0
    role: target
  - path: data/assays/skim-milk-casein-hydrolysis-assay.yaml
    sha256: 530b9188e1a37e3a0934bd5838e3acceb129499aa15ad7ea725ebee3aede00e3
    role: target
  - path: data/assays/soft-agar-swarming-motility-assay.yaml
    sha256: 1ca97d83d1792d0f73442efc33588daace2ccdcf554b3084d599018403da708e
    role: target
  - path: data/assays/starch-hydrolysis-iodine-assay.yaml
    sha256: 8bcf3250fca5a082997e10225069b24fb711ab384344958760cd7e71aa58ae1a
    role: target
  - path: data/assays/sudan-black-b-phb-granule-stain.yaml
    sha256: c0674976495b53f6d8a542f2dd07a1dfe66de3838b1db401d4aa9b73666c641c
    role: target
  - path: data/assays/temperature-growth-range-assay.yaml
    sha256: c114c3060be6b128120ba18f3fc33e5ebc5cbfadd383d6c2d5e573cfa8e36cf3
    role: target
  - path: data/assays/tributyrin-lipase-hydrolysis-assay.yaml
    sha256: e761c793647f13d019f383a3a50bc0e897a37cae2cc09aa9894b588768493eab
    role: target
  - path: data/assays/triple-sugar-iron-agar-assay.yaml
    sha256: 8e608a828ff1f635e44fc2d2a79be403d78169beb2a1d900950535ed12551bfd
    role: target
  - path: data/assays/tube-coagulase-plasma-assay.yaml
    sha256: 6e87ed847331c15b848f5c7a0f87592fa36db12ee7d6951b13ea0cd5bffac0ea
    role: target
  - path: data/assays/uv-radiation-cfu-survival-assay.yaml
    sha256: 35766d241956963117324b548afe685c100516a2febd70e4977d7e8d73e74d5e
    role: target
  - path: data/assays/viable-plate-count-cfu-assay.yaml
    sha256: 110ade4a45cae6028fc13b42d0a3b3bd6afab0464705bc108aa0fa8c3f40ef51
    role: target
  - path: data/assays/voges-proskauer-barritt-assay.yaml
    sha256: 50663dbe41ded8a3fd4b2be9e7559952e39cb836559f7b5140ecebdd8cce596a
    role: target
  - path: data/assays/water-activity-growth-tolerance-assay.yaml
    sha256: 3bef12db58dd4083cf76d48abbf66b3cfaba37beb661b3bd292274f9efdfd967
    role: target
  - path: data/assays/ziehl-neelsen-acid-fast-stain.yaml
    sha256: 7e854d20d74a749ff71702d86f640de1bcc0cda5e6cae7ea4348516aeea0c654
    role: target
  - path: docs/seed-provenance.md
    sha256: f6ee3ce52e16fb33caa118e9dffd8656bbd789dde131e3307eecdc1f5e520712
    role: context
  - path: history/records/acetylene-reduction-nitrogenase-assay/2026-12-10T063531Z-assay-microbio-curation-c4781a.yaml
    sha256: 3c6709ca4aa875deb69952881011c4bfd70fe47ac80fc4d12748a89d61631485
    role: context
  - path: history/records/acetylene-reduction-nitrogenase-assay/2026-12-10T071658Z-assay-microbio-curation-f069b2.yaml
    sha256: c817bcddcf83f880b8a7d8cf5d34ab025f157bc74785aaa830e42e3e8453e4ae
    role: context
  - path: history/records/agar-colony-morphology-pigmentation-assay/2026-12-10T072201Z-assay-microbio-curation-7006a3.yaml
    sha256: d3cab980c9460d7732bf2a857d1fbd2d4909f51bb018050745c911835de43f92
    role: context
  - path: history/records/agar-colony-morphology-pigmentation-assay/2026-12-10T073329Z-assay-microbio-curation-d42899.yaml
    sha256: 677bbb95412e481eb048f720150968eeb24d2f226c3dfac35f930682464546fd
    role: context
  - path: history/records/antimicrobial-time-kill-kinetic-assay/2026-12-10T063537Z-assay-microbio-curation-b4dfaa.yaml
    sha256: f983e7870d6ec84732c4a653946dbfbf6ddccefbb78014ca2baf5f7f69a9967e
    role: context
  - path: history/records/antimicrobial-time-kill-kinetic-assay/2026-12-10T071704Z-assay-microbio-curation-7fd10e.yaml
    sha256: e56f170f1b1e68e3d69791d4b3e138631b6409c55e86b5d86aba9a72b62c7f59
    role: context
  - path: history/records/api-miniaturized-biochemical-panel-assay/2026-12-10T063543Z-assay-microbio-curation-122b92.yaml
    sha256: 8f7294689dc0ee83fac2e2d6e29f5585b13e7ebb5423e4e511f1dbf46575af2b
    role: context
  - path: history/records/api-miniaturized-biochemical-panel-assay/2026-12-10T071709Z-assay-microbio-curation-2980c7.yaml
    sha256: f7a01f21d12db20df121a4076884b51d800954775be3cc3ac99b608024c2d4f3
    role: context
  - path: history/records/atp-bioluminescence-viability-assay/2026-12-10T063549Z-assay-microbio-curation-71f440.yaml
    sha256: eff165b291226084c746b6ee80363aa295344b2149b01d5871b5049c4a749657
    role: context
  - path: history/records/atp-bioluminescence-viability-assay/2026-12-10T071715Z-assay-microbio-curation-4d4aae.yaml
    sha256: 04be8c43f93b189f675c9a5a0393c2743e4bc23c3c6a686506896151e1f455d4
    role: context
  - path: history/records/auramine-o-fluorescence-acid-fast-stain/2026-12-10T063555Z-assay-microbio-curation-88b857.yaml
    sha256: 0cddaa77485e15416f5f4d1783069149c80d1a1dbdede7661dc40cde94fac9df
    role: context
  - path: history/records/auramine-o-fluorescence-acid-fast-stain/2026-12-10T071720Z-assay-microbio-curation-57b853.yaml
    sha256: df3fe98973f0639d7a8622a0bc193cbae3d60d22c6a202152870a0837e5b1fa4
    role: context
  - path: history/records/auxanographic-carbohydrate-assimilation-assay/2026-12-10T063602Z-assay-microbio-curation-b5bd98.yaml
    sha256: 6b3a6b1034f257abcdd3c67ad5dadda9e9d93f088957435049bbb7ec77afedf8
    role: context
  - path: history/records/bath-cell-surface-hydrophobicity-assay/2026-12-10T063608Z-assay-microbio-curation-ca6b75.yaml
    sha256: 015ecb4915084708666cdbfb35e8965f4c41c16bc234c469c62d148365c7c834
    role: context
  - path: history/records/bath-cell-surface-hydrophobicity-assay/2026-12-10T071726Z-assay-microbio-curation-69b9b4.yaml
    sha256: 1b6c98a0a5cb44f428386db9b040db1f8eb5ecd34a934f94d04494e13eda0625
    role: context
  - path: history/records/bile-solubility-deoxycholate-assay/2026-12-10T063614Z-assay-microbio-curation-37faa9.yaml
    sha256: 73669ed17adc3c619f20ab25830f3859c85f22a4c13decfb57411823ad15984e
    role: context
  - path: history/records/biolog-phenotype-microarray-assay/2026-12-10T063619Z-assay-microbio-curation-f5587b.yaml
    sha256: 387a9892acaa71352664e86dd084168aa60f54cf400831743d170f7fb6970133
    role: context
  - path: history/records/biolog-phenotype-microarray-assay/2026-12-10T071731Z-assay-microbio-curation-497b03.yaml
    sha256: 602addf3b89295b09e237ad266a3fcb6bed4d324f67e1c5449f5b32a8b0c8e44
    role: context
  - path: history/records/blood-agar-hemolysis-assay/2026-12-10T063625Z-assay-microbio-curation-c1efa7.yaml
    sha256: 32828f63f2cc96b191a78a640cbc94703a8e4560652feec0b496792aa4d6edfb
    role: context
  - path: history/records/broth-microdilution-mic-assay/2026-12-10T063632Z-assay-microbio-curation-1d8474.yaml
    sha256: 601377fa7d172da1f7e4a11a7330e0117941a10be4b0a4a4cb0ea2a7455ca8de
    role: context
  - path: history/records/broth-microdilution-mic-assay/2026-12-10T071737Z-assay-microbio-curation-64de7f.yaml
    sha256: 097ca0c46548eccfb4b80e328d5fc4f247836642629164ef3754c9d709bf28d5
    role: context
  - path: history/records/broth-microdilution-mic-assay/2026-12-10T073336Z-assay-microbio-curation-6d8e90.yaml
    sha256: 1eac18568060b02381384f75e2b7a611677b600e4801227e9f8b93439a5494f2
    role: context
  - path: history/records/camp-synergistic-hemolysis-assay/2026-12-10T063638Z-assay-microbio-curation-61064e.yaml
    sha256: 127555742616a80f1e3d1849bc832111057e9f22b40111172e6a88cb6913127f
    role: context
  - path: history/records/carbohydrate-fermentation-durham-assay/2026-12-10T063644Z-assay-microbio-curation-6f4470.yaml
    sha256: be54b0f9990956fe9ea4414e41d7656fb02e43ca8980bf48740d9455247fbaa0
    role: context
  - path: history/records/carbohydrate-fermentation-durham-assay/2026-12-10T071742Z-assay-microbio-curation-5c832b.yaml
    sha256: 7ea8929a4d30510f38c714ce731a9237908a5a3c2ab7f81ba111733d011cca44
    role: context
  - path: history/records/catalase-h2o2-slide-assay/2026-12-10T063650Z-assay-microbio-curation-e779fc.yaml
    sha256: 86b1f9b07668d6b61f1ed260037af5598131764ead5db06ea3676743633521fe
    role: context
  - path: history/records/catalase-h2o2-slide-assay/2026-12-10T071748Z-assay-microbio-curation-555d1f.yaml
    sha256: b5eac253308557d43d2d728811420d5711ca2df084c402bff7b9fbd1398dc8d5
    role: context
  - path: history/records/checkerboard-antimicrobial-interaction-assay/2026-12-10T063656Z-assay-microbio-curation-8ef37b.yaml
    sha256: 920a52a53836b87c90f26c2ad7cada18901d9b5847759325ae8fe91af2184ad0
    role: context
  - path: history/records/checkerboard-antimicrobial-interaction-assay/2026-12-10T071753Z-assay-microbio-curation-71a3db.yaml
    sha256: 2eeb58b3e63a7614cbdd762490bac49d1d417fb87bfea6dbbfe214c137e4a2c8
    role: context
  - path: history/records/christensen-urea-agar-urease-assay/2026-12-10T063702Z-assay-microbio-curation-544f87.yaml
    sha256: 52d4f9197b029c3e2186626d59325fe19853a50c831cf2b5bbcbd5534828fe37
    role: context
  - path: history/records/chrome-azurol-s-siderophore-assay/2026-12-10T063708Z-assay-microbio-curation-aea707.yaml
    sha256: c9b9674a09e99d5ffcc4374c30e1ff764f036741e21a0d2aead06f96dba03bd2
    role: context
  - path: history/records/chrome-azurol-s-siderophore-assay/2026-12-10T071759Z-assay-microbio-curation-00b498.yaml
    sha256: 05426e3196b53d5e60700274da2f2a8c278b9d8678c40fb34ee991d2f6c93cdb
    role: context
  - path: history/records/cmc-congo-red-cellulase-assay/2026-12-10T063713Z-assay-microbio-curation-5d5666.yaml
    sha256: 931a8c0b9c54f02c6a106541c1cf635305ecce08719421929367b492631b8452
    role: context
  - path: history/records/crystal-violet-microtiter-biofilm-assay/2026-12-10T063719Z-assay-microbio-curation-96d7f5.yaml
    sha256: 3a7104fc5afb2a63467d6a5698f02a53981127909e2f636c1c69331c5afb7ad2
    role: context
  - path: history/records/crystal-violet-microtiter-biofilm-assay/2026-12-10T071805Z-assay-microbio-curation-6a0754.yaml
    sha256: ba0298611c91a58dbf07de0b4f1f6a12846ee450ddf1c9b3ebed0c5022961799
    role: context
  - path: history/records/dnase-agar-hydrolysis-assay/2026-12-10T063725Z-assay-microbio-curation-bdcce3.yaml
    sha256: 35f8aa76b4ebca77c29a320a8be53bd466d58984d17dd2a5eca13baa3abcfbf7
    role: context
  - path: history/records/double-agar-overlay-phage-plaque-assay/2026-12-10T063731Z-assay-microbio-curation-74f88c.yaml
    sha256: f7b41c1d5e2199d42c4a6f15abcfe3dfa036508e312aee42ee5b79d258995b37
    role: context
  - path: history/records/double-agar-overlay-phage-plaque-assay/2026-12-10T071811Z-assay-microbio-curation-188f77.yaml
    sha256: 8963634e1d1775d56f76d29dd03bf71ef346e29d559ccb4887e25793cf8c4878
    role: context
  - path: history/records/drop-collapse-biosurfactant-assay/2026-12-10T063737Z-assay-microbio-curation-a4a791.yaml
    sha256: 7c3866fd6957a29d8d5854c83325e748ad6b2abb9e3d0005d4165fc8932f2a10
    role: context
  - path: history/records/emulsification-index-e24-biosurfactant-assay/2026-12-10T063743Z-assay-microbio-curation-607aad.yaml
    sha256: 3459589ae80a8d85cdfe734322d70019b90cc6287dd61d125d4d2847951aed96
    role: context
  - path: history/records/emulsification-index-e24-biosurfactant-assay/2026-12-10T071816Z-assay-microbio-curation-23ae8c.yaml
    sha256: 7755a3b708ca9d15fe041c022d86c0dc2e1eb5e7359843aed4143f936dc2ac0b
    role: context
  - path: history/records/esculin-hydrolysis-spot-assay/2026-12-10T063749Z-assay-microbio-curation-44018d.yaml
    sha256: 34a1033275ca1975cc0bd248db6a374fff11392c58fb920ac934d8c96399110f
    role: context
  - path: history/records/esculin-hydrolysis-spot-assay/2026-12-10T071822Z-assay-microbio-curation-13c584.yaml
    sha256: 13794bc537a2786c2c74786ba120629d365fd554caac02993dc41abd1a8e03ce
    role: context
  - path: history/records/ethanol-stress-tolerance-assay/2026-12-10T063755Z-assay-microbio-curation-446d1a.yaml
    sha256: 843372889142125e49e39760fdf9730212eb14fdee06faf8f6e6bfac689475ce
    role: context
  - path: history/records/ethanol-stress-tolerance-assay/2026-12-10T071827Z-assay-microbio-curation-941a93.yaml
    sha256: 87598ca06c8e3606409b4805d73e2c19aeaaaa24950c037bb6412da9ac786e8c
    role: context
  - path: history/records/fluid-thioglycollate-aerobic-anaerobic-growth-assay/2026-12-10T063801Z-assay-microbio-curation-ade3ee.yaml
    sha256: b3c96fc8ddd9393d397e617595299f4ea19de1a54095e0fd192e611217d478d0
    role: context
  - path: history/records/fluid-thioglycollate-aerobic-anaerobic-growth-assay/2026-12-10T071832Z-assay-microbio-curation-79b41d.yaml
    sha256: 86489fe5f023b34a901cf68b94036f0211e8f988de15bd1ea818b29870febaf8
    role: context
  - path: history/records/gelatin-liquefaction-hydrolysis-assay/2026-12-10T063808Z-assay-microbio-curation-0f0330.yaml
    sha256: 8d96fa2f084b4c855b5543c00d10eb8753d5c637d974076eb332041c501ac0a7
    role: context
  - path: history/records/gram-stain-microscopy/2026-12-10T063814Z-assay-microbio-curation-5c08ad.yaml
    sha256: 7cfb1fdfdbf7df729ce9a93b103491d0eec122d6acc343a1697a592fe44eccf6
    role: context
  - path: history/records/heavy-metal-mic-tolerance-assay/2026-12-10T063819Z-assay-microbio-curation-07ad78.yaml
    sha256: 0989988dabeeadcdcf26a0b75144d1379945a17f46832d6446402e7f0fba9afc
    role: context
  - path: history/records/heavy-metal-mic-tolerance-assay/2026-12-10T071838Z-assay-microbio-curation-af2d3d.yaml
    sha256: 1df621db3ca3c461c3cda911819f6d2013a655a61b44f967fed35f8ed14cfe36
    role: context
  - path: history/records/heavy-metal-mic-tolerance-assay/2026-12-10T073342Z-assay-microbio-curation-b4303e.yaml
    sha256: 7a866cd23069745dc8fc3b9e429a00eeda05d8a9b37eebee8bc981b72803f519
    role: context
  - path: history/records/hippurate-hydrolysis-ninhydrin-assay/2026-12-10T063825Z-assay-microbio-curation-23efb5.yaml
    sha256: 0e4992772bff83f47a83efa5b1ff5b80f10bbb7a38dc6935097e8eaf8e51c173
    role: context
  - path: history/records/hippurate-hydrolysis-ninhydrin-assay/2026-12-10T071843Z-assay-microbio-curation-9ad15b.yaml
    sha256: 285d8fb0376a344c8531a5d8098fc540a8362071ff317935241c734ec40b2356
    role: context
  - path: history/records/hugh-leifson-of-assay/2026-12-10T063831Z-assay-microbio-curation-5e0683.yaml
    sha256: d3f235de3a4d77a88a798d3bffbdf40861c7bc1a129cdd4882b10553979bc003
    role: context
  - path: history/records/hydrostatic-pressure-growth-assay/2026-12-10T063836Z-assay-microbio-curation-1f45e6.yaml
    sha256: de33ac1e4949a1320f9ea0574a1d5563bfc96d5e633852c366e83e84466eabd3
    role: context
  - path: history/records/hyperosmotic-glucose-tolerance-assay/2026-12-10T063842Z-assay-microbio-curation-30d1b1.yaml
    sha256: a37ae4c1e48ef41f812d89bf340a96ade270ada5e963c027352e367f67c3186d
    role: context
  - path: history/records/india-ink-capsule-stain/2026-12-10T063848Z-assay-microbio-curation-53b801.yaml
    sha256: b1ee9adc1473d15d290b5877cc489c380585978889e2572639aa4d4f2d0ecd87
    role: context
  - path: history/records/inorganic-phosphate-solubilization-assay/2026-12-10T063853Z-assay-microbio-curation-ae84f7.yaml
    sha256: 569f135898d6e55a2e821e80b6d524b347965cf515c12f64c5a77d1ba79e1e6d
    role: context
  - path: history/records/inorganic-phosphate-solubilization-assay/2026-12-10T071848Z-assay-microbio-curation-6be1be.yaml
    sha256: b71bb9ba3325bfca30bed062ef51f66656fea6b7498efdf168bf3c725180b36a
    role: context
  - path: history/records/kirby-bauer-disk-diffusion-assay/2026-12-10T063859Z-assay-microbio-curation-a3b8b7.yaml
    sha256: a357f3e8f8ce7ed4ea4104e28b4e492e2a31284217421175c8c7f812adfb6902
    role: context
  - path: history/records/kirby-bauer-disk-diffusion-assay/2026-12-10T071853Z-assay-microbio-curation-93a7c9.yaml
    sha256: 621aab9adc81abcd0aca1b0837c3c40d5ae64331b635a0b2a98c8076015f9302
    role: context
  - path: history/records/koh-string-gram-type-assay/2026-12-10T063905Z-assay-microbio-curation-fdff0d.yaml
    sha256: dfedddd09131267c22b1554d3793fa724430d2a6bc929f767029ba0df79af915
    role: context
  - path: history/records/koh-string-gram-type-assay/2026-12-10T071859Z-assay-microbio-curation-e38f82.yaml
    sha256: 0d9d25f2991cad7f9f2689d64b1ee1a09f58ff8e3203421b9322b5e3c4a9612a
    role: context
  - path: history/records/koh-string-gram-type-assay/2026-12-10T073348Z-assay-microbio-curation-4d5349.yaml
    sha256: 8864d97fa4c292ad538d43d75e3135322c9c0db0aa280320ed573f49119190f7
    role: context
  - path: history/records/kovacs-reagent-indole-assay/2026-12-10T063911Z-assay-microbio-curation-486ec0.yaml
    sha256: e28f865ddbfaa7f9fb00484d33c7a1e457a3eab8d9b2ec82a46272016e0ed0b8
    role: context
  - path: history/records/kovacs-reagent-indole-assay/2026-12-10T071904Z-assay-microbio-curation-682a9b.yaml
    sha256: f1903cfb3249bca47ad72d71be341d00e2fa4449b32b62ba09afea58e5c866e2
    role: context
  - path: history/records/lead-acetate-h2s-production-assay/2026-12-10T063916Z-assay-microbio-curation-4a8a03.yaml
    sha256: b8a1bf590adc0836662db4dd66610113f2768bd5f4bb36fbe45ba506bec4a84c
    role: context
  - path: history/records/lead-acetate-h2s-production-assay/2026-12-10T071909Z-assay-microbio-curation-edca19.yaml
    sha256: 8ecae23cc78405ee47babfc4b5e7646517e63a03e45397fee20e7f8bb541a465
    role: context
  - path: history/records/live-dead-syto9-pi-membrane-integrity-assay/2026-12-10T063922Z-assay-microbio-curation-3eb34d.yaml
    sha256: 15464030ca7000aa0894d903043661ce3ad2555e92b1cb523f6bb473b91242ff
    role: context
  - path: history/records/macconkey-lactose-differential-agar-assay/2026-12-10T063928Z-assay-microbio-curation-a6e369.yaml
    sha256: 0f0bb0c27455bddd4a618dfac7c080502aec4a09abca2c5f2ccc3bd523af52bf
    role: context
  - path: history/records/mannitol-salt-agar-assay/2026-12-10T063934Z-assay-microbio-curation-c46ec7.yaml
    sha256: f7a73f781ca4acc9acbc6091724511d727401d6298f79aa261a669466cab95bf
    role: context
  - path: history/records/mannitol-salt-agar-assay/2026-12-10T071914Z-assay-microbio-curation-fe8b28.yaml
    sha256: 018cbae3ed5dfb28ac1ca75259e54e891ef926b4cf0ab8302c116f6923fae51c
    role: context
  - path: history/records/methyl-red-broth-assay/2026-12-10T063939Z-assay-microbio-curation-de728c.yaml
    sha256: 47f548e7589d8950925dd769d51f7304b5b6cb2eb5598bf961c97998d586c096
    role: context
  - path: history/records/moeller-ornithine-decarboxylase-assay/2026-12-10T063945Z-assay-microbio-curation-1ed594.yaml
    sha256: 07463ff22075a4b1d4aec13e09c2d9671338015d05199cdfb21aeb817e9bb1d0
    role: context
  - path: history/records/moeller-ornithine-decarboxylase-assay/2026-12-10T071920Z-assay-microbio-curation-0fb42b.yaml
    sha256: c604e85db6c0f531489eb50ba9b52a612580343bfbaa6036e9f5dd5cda6a16e1
    role: context
  - path: history/records/moeller-ornithine-decarboxylase-assay/2026-12-10T073354Z-assay-microbio-curation-0e9c11.yaml
    sha256: 84a819349e2727ebd7332002bf9f1e1e49ed97e3cdcff635c3a8f7d3f4ae02d9
    role: context
  - path: history/records/most-probable-number-microplate-assay/2026-12-10T063951Z-assay-microbio-curation-da5025.yaml
    sha256: 17f8746207e1dc892609804aacc319a27f84bb4bf8e81b06c2a314135589df0d
    role: context
  - path: history/records/most-probable-number-microplate-assay/2026-12-10T071925Z-assay-microbio-curation-56806c.yaml
    sha256: a80bd802fb54bd087c8a98b78e54ee40b994584e594d5e1ec36bfb7d157bfa7c
    role: context
  - path: history/records/nacl-salinity-growth-tolerance-assay/2026-12-10T063956Z-assay-microbio-curation-ecdbe3.yaml
    sha256: 6e0b178d680830387e73a0cb1a0fdcf9a85f8fc78093e763b62a251c7f8b461e
    role: context
  - path: history/records/negative-stain-tem-flagellar-morphology/2026-12-10T064002Z-assay-microbio-curation-6f88f1.yaml
    sha256: f72502dbc49cfb2e9160df9fea0305d120bdb049e09a45af750900b29ce43944
    role: context
  - path: history/records/negative-stain-tem-flagellar-morphology/2026-12-10T071931Z-assay-microbio-curation-19db29.yaml
    sha256: 307aac99da871e93b09e23118e2b1c90eba9901b0829cfde3bd6b8f838d06e76
    role: context
  - path: history/records/nessler-ammonia-production-assay/2026-12-10T064008Z-assay-microbio-curation-123fb3.yaml
    sha256: e06fcf9f93ae09f0c15a0745cc36cfaafd69dab1b20fd54068e4c33a2684f7d9
    role: context
  - path: history/records/nessler-ammonia-production-assay/2026-12-10T071936Z-assay-microbio-curation-d25ff5.yaml
    sha256: fbc54b6e30eea2c2321831ce25e7f82268792a3caaf15c3c5fee07d84406e604
    role: context
  - path: history/records/nitrate-reduction-broth-assay/2026-12-10T064014Z-assay-microbio-curation-cd332e.yaml
    sha256: 33dd8686e7eb77b4fad303ad18048a36485b213b269649422b17bf8a73ca1f0c
    role: context
  - path: history/records/nitrate-reduction-broth-assay/2026-12-10T071941Z-assay-microbio-curation-bbce30.yaml
    sha256: 5c7931562cb70acc8fe87d06707e977c18f8c47122e3b92b737cb1594db01fa4
    role: context
  - path: history/records/nitrate-reduction-broth-assay/2026-12-10T073401Z-assay-microbio-curation-e7b865.yaml
    sha256: 7838b377232d4ce2544afeda90ff499989577d80f3778c68c32b91561397d15d
    role: context
  - path: history/records/oil-spreading-biosurfactant-assay/2026-12-10T064020Z-assay-microbio-curation-8ee7c5.yaml
    sha256: 0bc776417da823b4452b1166c9aad60714e16f03e57cc0ee5305c7a4104b80b0
    role: context
  - path: history/records/onpg-beta-galactosidase-assay/2026-12-10T064026Z-assay-microbio-curation-8bc668.yaml
    sha256: 2a9982f11ee7456226a62b8e5ff7c15f25b17c11706f5eea1719b130327470b3
    role: context
  - path: history/records/onpg-beta-galactosidase-assay/2026-12-10T071946Z-assay-microbio-curation-6c5f9d.yaml
    sha256: e18c66345b2b697fa7af153a4391bfde9d12bb790f7ed127d3e25cc3ca60beda
    role: context
  - path: history/records/onpg-beta-galactosidase-assay/2026-12-10T073407Z-assay-microbio-curation-1f258b.yaml
    sha256: 93e6ce4ee1fa6f83c61c8056009875a68266326c72a3ca907d2e75f5c9190874
    role: context
  - path: history/records/optical-density-od600-growth-assay/2026-12-10T064032Z-assay-microbio-curation-857f27.yaml
    sha256: a9393c87d2dad248ea6a5c6145eff579ff3d24c756a5ffced12745f446599013
    role: context
  - path: history/records/oxidase-tmpd-filter-paper-assay/2026-12-10T064038Z-assay-microbio-curation-4d5446.yaml
    sha256: 9a6937c97f100558a19cece41d146d1c5df707a5f1cfde78d2fcad0b7105d03d
    role: context
  - path: history/records/pectinase-iodine-plate-assay/2026-12-10T064043Z-assay-microbio-curation-af8dd2.yaml
    sha256: c168b0e66788086dc6623d9f6a3afbaa50916f77d49d298a8948f4c65226db04
    role: context
  - path: history/records/pectinase-iodine-plate-assay/2026-12-10T071951Z-assay-microbio-curation-4371f6.yaml
    sha256: 0b74bb0a02805713ff6c00940403b4ba20f4acafc670fe740b872f4390be0cd7
    role: context
  - path: history/records/pectinase-iodine-plate-assay/2026-12-10T073414Z-assay-microbio-curation-cfae29.yaml
    sha256: 3d929d74fe302879b628da8e2b2776cfcb05ef912fc9ee0d522f2a0154be898d
    role: context
  - path: history/records/ph-growth-range-assay/2026-12-10T064049Z-assay-microbio-curation-82c2c8.yaml
    sha256: 078d9248b7b96d9534de26678c304c78fa6fd989bf73e7b37bb1f3cb7d853d7f
    role: context
  - path: history/records/picric-acid-hcn-production-assay/2026-12-10T064054Z-assay-microbio-curation-31f01b.yaml
    sha256: 3769da66fad05003ca1a1b02ebec95c7062a0a08693c338846ecf3684ebd5459
    role: context
  - path: history/records/polygalacturonase-dns-reducing-sugar-assay/2026-12-10T072209Z-assay-microbio-curation-3ba7f2.yaml
    sha256: b4fcb47d0c110127b833902ac553a96253d56a3e17ee7465ba12974d14b5ffb9
    role: context
  - path: history/records/resazurin-microplate-viability-assay/2026-12-10T064100Z-assay-microbio-curation-dc41a2.yaml
    sha256: 1b6d9b20a43af7bf34b4a2834f57ad8ef4a7be7683d49867850b3ec3636ae957
    role: context
  - path: history/records/resazurin-microplate-viability-assay/2026-12-10T071957Z-assay-microbio-curation-c966ba.yaml
    sha256: 3b095444996eb94dcdf22f2c93ca1bc1bb35719caa79b4d7bc7efccb0153f5fa
    role: context
  - path: history/records/salkowski-colorimetric-iaa-assay/2026-12-10T064106Z-assay-microbio-curation-fa1b53.yaml
    sha256: 5e9686bc2b06ce2b82d09b76d9ef5b8ec19f603b7c45958096e32172639713e8
    role: context
  - path: history/records/salkowski-colorimetric-iaa-assay/2026-12-10T072002Z-assay-microbio-curation-bbc602.yaml
    sha256: e4ea186cab350acdee1d1c516b34b7f274baab5982f2c0ec01c163514ee9d79b
    role: context
  - path: history/records/schaeffer-fulton-endospore-stain/2026-12-10T064111Z-assay-microbio-curation-7038d0.yaml
    sha256: 643608270fce26f072559272fc25f5914e521ccb6c2ce0eda8efd81ef1427986
    role: context
  - path: history/records/sem-cell-and-colony-morphometry/2026-12-10T064116Z-assay-microbio-curation-b9612e.yaml
    sha256: 54bbb25a46458fc9d1f99a58eaaa6b0df4d9ee87916500c78c9137b504a039a4
    role: context
  - path: history/records/sem-cell-and-colony-morphometry/2026-12-10T072008Z-assay-microbio-curation-f4a3c7.yaml
    sha256: 8e94c92825396dc6f5a14188d03ffb7359232762bad3e00d7eb292c541213fc2
    role: context
  - path: history/records/sem-cell-and-colony-morphometry/2026-12-10T073420Z-assay-microbio-curation-2ace66.yaml
    sha256: fa316321cf997d05a71673b2f31a708744e3c85019d79440c5f918d86c7b84aa
    role: context
  - path: history/records/semisolid-agar-oxygen-requirement-assay/2026-12-10T064122Z-assay-microbio-curation-c100af.yaml
    sha256: 14fd9418f33331f4d6f473d1f369a8b90f56cf0f019853e1dbd58f379dca6286
    role: context
  - path: history/records/sim-semisolid-agar-motility-assay/2026-12-10T064127Z-assay-microbio-curation-ed8c1e.yaml
    sha256: a123affcb713ea742fc018a87af1254ec03da451ac5fcf58a7e5398a8a8ae435
    role: context
  - path: history/records/simmons-citrate-utilization-assay/2026-12-10T064132Z-assay-microbio-curation-e32f8b.yaml
    sha256: 1c55d3320b8dd933e8fcb8041eb560670b28c8814fa3328ab7837db4e575f12b
    role: context
  - path: history/records/simmons-citrate-utilization-assay/2026-12-10T072014Z-assay-microbio-curation-1e236d.yaml
    sha256: e319494139bb6b275b921b5a4adc22b70f524399f613411f069cd7d2586ee88b
    role: context
  - path: history/records/skim-milk-casein-hydrolysis-assay/2026-12-10T064137Z-assay-microbio-curation-7d9826.yaml
    sha256: faf248ddef1b00822864c9f5b8d9282f7132ccb24937e60069103ffc7575a065
    role: context
  - path: history/records/soft-agar-swarming-motility-assay/2026-12-10T064143Z-assay-microbio-curation-6c25e5.yaml
    sha256: f4dae9c20b49e0b3ad79530f2fbbafc4733fb8514b42f4ad432a4d3f5e3134f7
    role: context
  - path: history/records/starch-hydrolysis-iodine-assay/2026-12-10T064148Z-assay-microbio-curation-7254c8.yaml
    sha256: aa0048f10da5c6d9794cc3cbaf19aefe612a86258191883922e1dddf2117fff8
    role: context
  - path: history/records/starch-hydrolysis-iodine-assay/2026-12-10T072019Z-assay-microbio-curation-c3fbfe.yaml
    sha256: 91693200de884fa5c041ad50d99a232e40cd5a98276cf06dd80ff12266735337
    role: context
  - path: history/records/sudan-black-b-phb-granule-stain/2026-12-10T064153Z-assay-microbio-curation-bc84ee.yaml
    sha256: 08add2eae657401a6f2c7f12671cad700b694971ab70a342eb37331244d5e3af
    role: context
  - path: history/records/temperature-growth-range-assay/2026-12-10T064159Z-assay-microbio-curation-06910a.yaml
    sha256: d9e76660cb12f724a65f159eadcb49706f0c04d070e2b3c1b8e85c7c13ecab3f
    role: context
  - path: history/records/temperature-growth-range-assay/2026-12-10T072026Z-assay-microbio-curation-457235.yaml
    sha256: bebb119969d49c5777f9cf6e76ccaf0ef3eaaa3961035be98f035f177550e46b
    role: context
  - path: history/records/tributyrin-lipase-hydrolysis-assay/2026-12-10T064205Z-assay-microbio-curation-c04c41.yaml
    sha256: 8ad50ec6d24a32ae8ea7fb8ec4ac1de4e2215cae7195887f99fe8f5d2acbb3a4
    role: context
  - path: history/records/tributyrin-lipase-hydrolysis-assay/2026-12-10T072034Z-assay-microbio-curation-cbede3.yaml
    sha256: 95f15a1589f1c626c35804636ce5733de787b635d2bd857a68501cdac21281a7
    role: context
  - path: history/records/triple-sugar-iron-agar-assay/2026-12-10T064210Z-assay-microbio-curation-c465a5.yaml
    sha256: a2687f7cac3a40b5d1f981e1ec28215ee4a820c0da56eda9d5e0e3446349ace7
    role: context
  - path: history/records/tube-coagulase-plasma-assay/2026-12-10T064216Z-assay-microbio-curation-029731.yaml
    sha256: cb6dad98b9ad35d6f17c3a09c07ce3fbca84b77896038551a855f3b8d3eda247
    role: context
  - path: history/records/tube-coagulase-plasma-assay/2026-12-10T072042Z-assay-microbio-curation-978ef9.yaml
    sha256: 28ae1b560012f4717204491196cdee6382754555bbac64ad22663821c191ff9b
    role: context
  - path: history/records/uv-radiation-cfu-survival-assay/2026-12-10T064221Z-assay-microbio-curation-eb3365.yaml
    sha256: e9b054f65ef738acfb9f3f03dd0b2955e3b46612d3fe97bed50e248b923256ef
    role: context
  - path: history/records/uv-radiation-cfu-survival-assay/2026-12-10T072049Z-assay-microbio-curation-345c1f.yaml
    sha256: 33e22ffd79427efa6af3d1627241e981f7574beeba7882f40d9093a428661f0a
    role: context
  - path: history/records/viable-plate-count-cfu-assay/2026-12-10T064227Z-assay-microbio-curation-40ab9b.yaml
    sha256: 750f7ab79cf2514046d6019d42db29c7fd35fec473b941139f41274433d2187d
    role: context
  - path: history/records/voges-proskauer-barritt-assay/2026-12-10T064232Z-assay-microbio-curation-61b323.yaml
    sha256: fe1d554ea4debee82201d62f9914fa228d51b7839811f32e5990f1c1549a27a7
    role: context
  - path: history/records/water-activity-growth-tolerance-assay/2026-12-10T064237Z-assay-microbio-curation-d1e451.yaml
    sha256: 0f2b2680dfcab95ab1c53d9159317fd7fd77749437a90acfb92a1cfae8b15f9e
    role: context
  - path: history/records/water-activity-growth-tolerance-assay/2026-12-10T072057Z-assay-microbio-curation-ff535f.yaml
    sha256: b82f491c2563d66dee63b481dba2aed7a4a21730005be4b142303a8e626ff1b0
    role: context
  - path: history/records/ziehl-neelsen-acid-fast-stain/2026-12-10T064243Z-assay-microbio-curation-59d698.yaml
    sha256: e2ff52578fcaa52a9992cdd6ee7adca0e85d33d839fbac66c7d060bcb98eab36
    role: context
  - path: history/records/ziehl-neelsen-acid-fast-stain/2026-12-10T072105Z-assay-microbio-curation-3c70a6.yaml
    sha256: ac18e09bcecffb26aa7046d1905e9358aa08c8ec7422104ed8d6f93e9dd55b6d
    role: context
  - path: src/assaymech/cli.py
    sha256: 4f7ce9ad2b92e6365c1e3f14c400d7674a077261cec806c958475a2c84f0723a
    role: context
  - path: src/assaymech/schema/assaymech.yaml
    sha256: 6c460886731a10e803c2143a04930d9c3791b722f083d243395a918dbf8f3d85
    role: context
  - path: src/assaymech/seed_audit.py
    sha256: c5402aa4790626d22baebf9a91e3c7435c146519e03202f1c99dcbf72b487b2d
    role: context
  - path: src/assaymech/validate.py
    sha256: 547afc5693ea2de8367d27ca18f84f6748272c12378d45d5f98c1881601f6944
    role: context
  - path: tests/test_seed_evidence.py
    sha256: c593b571046b845ecdeb03507ed923be823cc9342766f43188d5f0264f565d7b
    role: context
scope:
  description: All 78 newly added operational microbiology characterization assay
    records plus all 71 rows of the expanded bounded METPO role inventory at commit
    97c58ad, audited together with all 53 primary JATS XML sources, source projections,
    hardened seed_audit.py invariants, and regression tests.
  selection: All 78 non-initial-seed data/assays/*.yaml records and /rows/0 through
    /rows/70 in curation/metpo-role-inventory.json at commit 97c58ad.
  coverage: full
  population_size: 149
  reviewed_target_ids:
  - AssayMech:acetylene-reduction-nitrogenase-assay
  - AssayMech:agar-colony-morphology-pigmentation-assay
  - AssayMech:antimicrobial-time-kill-kinetic-assay
  - AssayMech:api-miniaturized-biochemical-panel-assay
  - AssayMech:atp-bioluminescence-viability-assay
  - AssayMech:auramine-o-fluorescence-acid-fast-stain
  - AssayMech:auxanographic-carbohydrate-assimilation-assay
  - AssayMech:bath-cell-surface-hydrophobicity-assay
  - AssayMech:bile-solubility-deoxycholate-assay
  - AssayMech:biolog-phenotype-microarray-assay
  - AssayMech:blood-agar-hemolysis-assay
  - AssayMech:broth-microdilution-mic-assay
  - AssayMech:camp-synergistic-hemolysis-assay
  - AssayMech:carbohydrate-fermentation-durham-assay
  - AssayMech:catalase-h2o2-slide-assay
  - AssayMech:checkerboard-antimicrobial-interaction-assay
  - AssayMech:christensen-urea-agar-urease-assay
  - AssayMech:chrome-azurol-s-siderophore-assay
  - AssayMech:cmc-congo-red-cellulase-assay
  - AssayMech:crystal-violet-microtiter-biofilm-assay
  - AssayMech:dnase-agar-hydrolysis-assay
  - AssayMech:double-agar-overlay-phage-plaque-assay
  - AssayMech:drop-collapse-biosurfactant-assay
  - AssayMech:emulsification-index-e24-biosurfactant-assay
  - AssayMech:esculin-hydrolysis-spot-assay
  - AssayMech:ethanol-stress-tolerance-assay
  - AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay
  - AssayMech:gelatin-liquefaction-hydrolysis-assay
  - AssayMech:gram-stain-microscopy
  - AssayMech:heavy-metal-mic-tolerance-assay
  - AssayMech:hippurate-hydrolysis-ninhydrin-assay
  - AssayMech:hugh-leifson-of-assay
  - AssayMech:hydrostatic-pressure-growth-assay
  - AssayMech:hyperosmotic-glucose-tolerance-assay
  - AssayMech:india-ink-capsule-stain
  - AssayMech:inorganic-phosphate-solubilization-assay
  - AssayMech:kirby-bauer-disk-diffusion-assay
  - AssayMech:koh-string-gram-type-assay
  - AssayMech:kovacs-reagent-indole-assay
  - AssayMech:lead-acetate-h2s-production-assay
  - AssayMech:live-dead-syto9-pi-membrane-integrity-assay
  - AssayMech:macconkey-lactose-differential-agar-assay
  - AssayMech:mannitol-salt-agar-assay
  - AssayMech:methyl-red-broth-assay
  - AssayMech:moeller-ornithine-decarboxylase-assay
  - AssayMech:most-probable-number-microplate-assay
  - AssayMech:nacl-salinity-growth-tolerance-assay
  - AssayMech:negative-stain-tem-flagellar-morphology
  - AssayMech:nessler-ammonia-production-assay
  - AssayMech:nitrate-reduction-broth-assay
  - AssayMech:oil-spreading-biosurfactant-assay
  - AssayMech:onpg-beta-galactosidase-assay
  - AssayMech:optical-density-od600-growth-assay
  - AssayMech:oxidase-tmpd-filter-paper-assay
  - AssayMech:pectinase-iodine-plate-assay
  - AssayMech:ph-growth-range-assay
  - AssayMech:picric-acid-hcn-production-assay
  - AssayMech:polygalacturonase-dns-reducing-sugar-assay
  - AssayMech:resazurin-microplate-viability-assay
  - AssayMech:salkowski-colorimetric-iaa-assay
  - AssayMech:schaeffer-fulton-endospore-stain
  - AssayMech:sem-cell-and-colony-morphometry
  - AssayMech:semisolid-agar-oxygen-requirement-assay
  - AssayMech:sim-semisolid-agar-motility-assay
  - AssayMech:simmons-citrate-utilization-assay
  - AssayMech:skim-milk-casein-hydrolysis-assay
  - AssayMech:soft-agar-swarming-motility-assay
  - AssayMech:starch-hydrolysis-iodine-assay
  - AssayMech:sudan-black-b-phb-granule-stain
  - AssayMech:temperature-growth-range-assay
  - AssayMech:tributyrin-lipase-hydrolysis-assay
  - AssayMech:triple-sugar-iron-agar-assay
  - AssayMech:tube-coagulase-plasma-assay
  - AssayMech:uv-radiation-cfu-survival-assay
  - AssayMech:viable-plate-count-cfu-assay
  - AssayMech:voges-proskauer-barritt-assay
  - AssayMech:water-activity-growth-tolerance-assay
  - AssayMech:ziehl-neelsen-acid-fast-stain
  - selection:METPO:1000531
  - selection:METPO:1000532
  - selection:METPO:1000533
  - selection:METPO:1000601
  - selection:METPO:1000613
  - selection:METPO:1000629
  - selection:METPO:1000666
  - selection:METPO:1000697
  - selection:METPO:1000698
  - selection:METPO:1000699
  - selection:METPO:1000700
  - selection:METPO:1000701
  - selection:METPO:1000702
  - selection:METPO:1000703
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1005010
  - selection:METPO:1005011
  - selection:METPO:1005012
  - selection:METPO:1005013
  - selection:METPO:1005014
  - selection:METPO:1005015
  - selection:METPO:1005016
  - selection:METPO:1005017
  - selection:METPO:1005018
  - selection:METPO:1005025
  - selection:METPO:1005026
  - selection:METPO:1005027
  - selection:METPO:1005039
  - selection:METPO:1007005
  - selection:METPO:1007062
  - selection:METPO:1007070
  - selection:METPO:1007072
  - selection:METPO:1007073
  - selection:METPO:1007074
  - selection:METPO:1007076
  - selection:METPO:1007077
  - selection:METPO:1007080
  - selection:METPO:1007081
  - selection:METPO:1007082
  - selection:METPO:1007083
  - selection:METPO:1007084
  - selection:METPO:1007085
  - selection:METPO:1007086
  - selection:METPO:1007087
  - selection:METPO:1007088
  - selection:METPO:1007089
  - selection:METPO:1007090
  - selection:METPO:1007091
  - selection:METPO:1007092
  - selection:METPO:2000003
  - selection:METPO:2000004
  - selection:METPO:2000005
  - selection:METPO:2000006
  - selection:METPO:2000011
  - selection:METPO:2000012
  - selection:METPO:2000013
  - selection:METPO:2000016
  - selection:METPO:2000017
  - selection:METPO:2000019
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  exclusions:
  - target: Nine pre-existing initial seed records (6 METPO assay concepts and 3 CMM
      operational assays)
    reason: Previously reviewed in 20261109T025518Z-independent-initial-assay-seed;
      verified byte-for-byte unchanged along with their original history sidecars
      and review bundle.
  - target: Other upstream METPO terms and unselected CMMMech records
    reason: The review denominator is the explicitly selected 78-assay microbiology
      cohort and 71-row bounded METPO inventory; all 78 microbiology records carry
      explicit cmmmech research gaps.
targets:
- target_id: AssayMech:acetylene-reduction-nitrogenase-assay
  path: data/assays/acetylene-reduction-nitrogenase-assay.yaml
  label: Acetylene reduction gas-chromatography (ARA) nitrogenase activity assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/acetylene-reduction-nitrogenase-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:agar-colony-morphology-pigmentation-assay
  path: data/assays/agar-colony-morphology-pigmentation-assay.yaml
  label: Macroscopic agar colony morphology and pigmentation assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/agar-colony-morphology-pigmentation-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:antimicrobial-time-kill-kinetic-assay
  path: data/assays/antimicrobial-time-kill-kinetic-assay.yaml
  label: Antimicrobial time-kill kinetic bactericidal CFU assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/antimicrobial-time-kill-kinetic-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:api-miniaturized-biochemical-panel-assay
  path: data/assays/api-miniaturized-biochemical-panel-assay.yaml
  label: API miniaturized chromogenic and enzymatic strip profiling assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/api-miniaturized-biochemical-panel-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:atp-bioluminescence-viability-assay
  path: data/assays/atp-bioluminescence-viability-assay.yaml
  label: Luciferin-luciferase ATP bioluminescence (RLU) microbial detection assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/atp-bioluminescence-viability-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:auramine-o-fluorescence-acid-fast-stain
  path: data/assays/auramine-o-fluorescence-acid-fast-stain.yaml
  label: Auramine O LED fluorescence acid-fast microscopy assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/auramine-o-fluorescence-acid-fast-stain.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:auxanographic-carbohydrate-assimilation-assay
  path: data/assays/auxanographic-carbohydrate-assimilation-assay.yaml
  label: Auxanographic yeast-nitrogen-base (YNB) agar sole-carbohydrate assimilation
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/auxanographic-carbohydrate-assimilation-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:bath-cell-surface-hydrophobicity-assay
  path: data/assays/bath-cell-surface-hydrophobicity-assay.yaml
  label: Bacterial adhesion to hydrocarbons (BATH) cell-surface hydrophobicity assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/bath-cell-surface-hydrophobicity-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:bile-solubility-deoxycholate-assay
  path: data/assays/bile-solubility-deoxycholate-assay.yaml
  label: Spectrophotometric sodium deoxycholate bile-solubility lysis assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/bile-solubility-deoxycholate-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:biolog-phenotype-microarray-assay
  path: data/assays/biolog-phenotype-microarray-assay.yaml
  label: Biolog Phenotype MicroArray tetrazolium-redox respiration profiling assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/biolog-phenotype-microarray-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:blood-agar-hemolysis-assay
  path: data/assays/blood-agar-hemolysis-assay.yaml
  label: Blood agar hemolysis (alpha, beta, gamma) plate assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/blood-agar-hemolysis-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:broth-microdilution-mic-assay
  path: data/assays/broth-microdilution-mic-assay.yaml
  label: Broth microdilution minimum inhibitory concentration (MIC) and MBC assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/broth-microdilution-mic-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:camp-synergistic-hemolysis-assay
  path: data/assays/camp-synergistic-hemolysis-assay.yaml
  label: Christie-Atkins-Munch-Petersen (CAMP) synergistic hemolysis blood-agar assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/camp-synergistic-hemolysis-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:carbohydrate-fermentation-durham-assay
  path: data/assays/carbohydrate-fermentation-durham-assay.yaml
  label: Phenol red carbohydrate fermentation broth with Durham tube assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/carbohydrate-fermentation-durham-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:catalase-h2o2-slide-assay
  path: data/assays/catalase-h2o2-slide-assay.yaml
  label: 3% hydrogen peroxide slide catalase effervescence assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/catalase-h2o2-slide-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:checkerboard-antimicrobial-interaction-assay
  path: data/assays/checkerboard-antimicrobial-interaction-assay.yaml
  label: Two-dimensional broth microdilution checkerboard antimicrobial interaction
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/checkerboard-antimicrobial-interaction-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:christensen-urea-agar-urease-assay
  path: data/assays/christensen-urea-agar-urease-assay.yaml
  label: Christensen urea agar phenol-red urease hydrolysis assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/christensen-urea-agar-urease-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:chrome-azurol-s-siderophore-assay
  path: data/assays/chrome-azurol-s-siderophore-assay.yaml
  label: Chrome Azurol S (CAS) blue-agar siderophore iron-chelation halo assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/chrome-azurol-s-siderophore-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:cmc-congo-red-cellulase-assay
  path: data/assays/cmc-congo-red-cellulase-assay.yaml
  label: Carboxymethyl cellulose (CMC) Congo-red cellulase plate assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/cmc-congo-red-cellulase-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:crystal-violet-microtiter-biofilm-assay
  path: data/assays/crystal-violet-microtiter-biofilm-assay.yaml
  label: Crystal violet 96-well microtiter biofilm biomass assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/crystal-violet-microtiter-biofilm-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:dnase-agar-hydrolysis-assay
  path: data/assays/dnase-agar-hydrolysis-assay.yaml
  label: DNase agar hydrochloric-acid precipitation hydrolysis assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/dnase-agar-hydrolysis-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:double-agar-overlay-phage-plaque-assay
  path: data/assays/double-agar-overlay-phage-plaque-assay.yaml
  label: Double-agar overlay (DLA) bacteriophage plaque (PFU) enumeration assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/double-agar-overlay-phage-plaque-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:drop-collapse-biosurfactant-assay
  path: data/assays/drop-collapse-biosurfactant-assay.yaml
  label: 96-well oil-coated microplate drop-collapse biosurfactant assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/drop-collapse-biosurfactant-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:emulsification-index-e24-biosurfactant-assay
  path: data/assays/emulsification-index-e24-biosurfactant-assay.yaml
  label: 24-hour hydrocarbon emulsification index (E24) biosurfactant assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/emulsification-index-e24-biosurfactant-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:esculin-hydrolysis-spot-assay
  path: data/assays/esculin-hydrolysis-spot-assay.yaml
  label: Rapid sodium chloride-esculin-ferric-citrate hydrolysis spot assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/esculin-hydrolysis-spot-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:ethanol-stress-tolerance-assay
  path: data/assays/ethanol-stress-tolerance-assay.yaml
  label: Ethanol stress growth, fermentation gas, and CFU survival percentage assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/ethanol-stress-tolerance-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay
  path: data/assays/fluid-thioglycollate-aerobic-anaerobic-growth-assay.yaml
  label: Fluid thioglycollate and soybean-casein digest direct-inoculation sterility
    growth assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/fluid-thioglycollate-aerobic-anaerobic-growth-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:gelatin-liquefaction-hydrolysis-assay
  path: data/assays/gelatin-liquefaction-hydrolysis-assay.yaml
  label: Nutrient-gelatin liquefaction gelatinase hydrolysis tube assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/gelatin-liquefaction-hydrolysis-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:gram-stain-microscopy
  path: data/assays/gram-stain-microscopy.yaml
  label: Standardized automated Gram stain microscopy assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/gram-stain-microscopy.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:heavy-metal-mic-tolerance-assay
  path: data/assays/heavy-metal-mic-tolerance-assay.yaml
  label: Heavy-metal broth-dilution minimum inhibitory concentration (MIC) tolerance
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/heavy-metal-mic-tolerance-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:hippurate-hydrolysis-ninhydrin-assay
  path: data/assays/hippurate-hydrolysis-ninhydrin-assay.yaml
  label: Sodium hippurate hydrolysis ninhydrin overlay assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/hippurate-hydrolysis-ninhydrin-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:hugh-leifson-of-assay
  path: data/assays/hugh-leifson-of-assay.yaml
  label: Hugh-Leifson paired open and mineral-oil oxidation-fermentation (O-F) tube
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/hugh-leifson-of-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:hydrostatic-pressure-growth-assay
  path: data/assays/hydrostatic-pressure-growth-assay.yaml
  label: High hydrostatic pressure microbial cultivation and growth-yield assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/hydrostatic-pressure-growth-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:hyperosmotic-glucose-tolerance-assay
  path: data/assays/hyperosmotic-glucose-tolerance-assay.yaml
  label: Hyperosmotic high-glucose broth dry-mass growth tolerance assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/hyperosmotic-glucose-tolerance-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:india-ink-capsule-stain
  path: data/assays/india-ink-capsule-stain.yaml
  label: India ink negative capsule staining microscopy assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/india-ink-capsule-stain.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:inorganic-phosphate-solubilization-assay
  path: data/assays/inorganic-phosphate-solubilization-assay.yaml
  label: Pikovskaya hydroxyapatite molybdenum-blue inorganic phosphate solubilization
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/inorganic-phosphate-solubilization-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:kirby-bauer-disk-diffusion-assay
  path: data/assays/kirby-bauer-disk-diffusion-assay.yaml
  label: Antimicrobial disk diffusion susceptibility assay (Kirby-Bauer / CLSI)
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/kirby-bauer-disk-diffusion-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:koh-string-gram-type-assay
  path: data/assays/koh-string-gram-type-assay.yaml
  label: 3% potassium hydroxide (KOH) string Gram-type assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/koh-string-gram-type-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:kovacs-reagent-indole-assay
  path: data/assays/kovacs-reagent-indole-assay.yaml
  label: Kovacs reagent spectrophotometric supernatant indole assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/kovacs-reagent-indole-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:lead-acetate-h2s-production-assay
  path: data/assays/lead-acetate-h2s-production-assay.yaml
  label: Lead-acetate paper strip hydrogen sulfide (H2S) production assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/lead-acetate-h2s-production-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:live-dead-syto9-pi-membrane-integrity-assay
  path: data/assays/live-dead-syto9-pi-membrane-integrity-assay.yaml
  label: SYTO 9 and propidium iodide dual-fluorescence membrane-integrity assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/live-dead-syto9-pi-membrane-integrity-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:macconkey-lactose-differential-agar-assay
  path: data/assays/macconkey-lactose-differential-agar-assay.yaml
  label: MacConkey agar selective-differential lactose fermentation plate assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/macconkey-lactose-differential-agar-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:mannitol-salt-agar-assay
  path: data/assays/mannitol-salt-agar-assay.yaml
  label: Mannitol Salt Agar (MSA) selective-differential halotolerance and mannitol
    fermentation assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/mannitol-salt-agar-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:methyl-red-broth-assay
  path: data/assays/methyl-red-broth-assay.yaml
  label: MR-VP broth methyl red mixed-acid fermentation assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/methyl-red-broth-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:moeller-ornithine-decarboxylase-assay
  path: data/assays/moeller-ornithine-decarboxylase-assay.yaml
  label: Moeller mineral-oil-overlaid ornithine decarboxylase microplate assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/moeller-ornithine-decarboxylase-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:most-probable-number-microplate-assay
  path: data/assays/most-probable-number-microplate-assay.yaml
  label: Miniaturized 96-well Most Probable Number (MPN) liquid-dilution enumeration
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/most-probable-number-microplate-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:nacl-salinity-growth-tolerance-assay
  path: data/assays/nacl-salinity-growth-tolerance-assay.yaml
  label: Graded NaCl salinity growth tolerance assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/nacl-salinity-growth-tolerance-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:negative-stain-tem-flagellar-morphology
  path: data/assays/negative-stain-tem-flagellar-morphology.yaml
  label: Negative-stain transmission electron microscopy (TEM) flagellar and cellular
    morphology assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/negative-stain-tem-flagellar-morphology.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:nessler-ammonia-production-assay
  path: data/assays/nessler-ammonia-production-assay.yaml
  label: Peptone-water Nessler's reagent ammonia production assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/nessler-ammonia-production-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:nitrate-reduction-broth-assay
  path: data/assays/nitrate-reduction-broth-assay.yaml
  label: Nitrate broth sulfanilic-acid/naphthylamine and zinc-dust reduction assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/nitrate-reduction-broth-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:oil-spreading-biosurfactant-assay
  path: data/assays/oil-spreading-biosurfactant-assay.yaml
  label: Oil-spreading Petri-dish interfacial clearance biosurfactant assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/oil-spreading-biosurfactant-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:onpg-beta-galactosidase-assay
  path: data/assays/onpg-beta-galactosidase-assay.yaml
  label: o-Nitrophenyl-beta-D-galactopyranoside (ONPG) colorimetric beta-galactosidase
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/onpg-beta-galactosidase-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:optical-density-od600-growth-assay
  path: data/assays/optical-density-od600-growth-assay.yaml
  label: Calibrated microplate optical density (OD600) microbial growth assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/optical-density-od600-growth-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:oxidase-tmpd-filter-paper-assay
  path: data/assays/oxidase-tmpd-filter-paper-assay.yaml
  label: Tetramethyl-p-phenylenediamine (TMPD) filter-paper cytochrome c oxidase assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/oxidase-tmpd-filter-paper-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:pectinase-iodine-plate-assay
  path: data/assays/pectinase-iodine-plate-assay.yaml
  label: Citrus-pectin agar Lugol's iodine halo pectinase plate assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/pectinase-iodine-plate-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:ph-growth-range-assay
  path: data/assays/ph-growth-range-assay.yaml
  label: pH-gradient microbial growth range assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/ph-growth-range-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:picric-acid-hcn-production-assay
  path: data/assays/picric-acid-hcn-production-assay.yaml
  label: Glycine-supplemented agar alkaline picric-acid filter-paper HCN production
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/picric-acid-hcn-production-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:polygalacturonase-dns-reducing-sugar-assay
  path: data/assays/polygalacturonase-dns-reducing-sugar-assay.yaml
  label: Polygalacturonic acid DNS reducing-sugar pectinase spectrophotometric assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/polygalacturonase-dns-reducing-sugar-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:resazurin-microplate-viability-assay
  path: data/assays/resazurin-microplate-viability-assay.yaml
  label: Resazurin (AlamarBlue) fluorometric metabolic viability microplate assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/resazurin-microplate-viability-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:salkowski-colorimetric-iaa-assay
  path: data/assays/salkowski-colorimetric-iaa-assay.yaml
  label: Salkowski colorimetric indole-3-acetic acid (IAA) screening assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/salkowski-colorimetric-iaa-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:schaeffer-fulton-endospore-stain
  path: data/assays/schaeffer-fulton-endospore-stain.yaml
  label: Schaeffer-Fulton malachite-green endospore staining microscopy assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/schaeffer-fulton-endospore-stain.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:sem-cell-and-colony-morphometry
  path: data/assays/sem-cell-and-colony-morphometry.yaml
  label: Scanning electron microscopy (SEM) cellular morphometry assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/sem-cell-and-colony-morphometry.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:semisolid-agar-oxygen-requirement-assay
  path: data/assays/semisolid-agar-oxygen-requirement-assay.yaml
  label: Semisolid agar stab oxygen-requirement classification assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/semisolid-agar-oxygen-requirement-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:sim-semisolid-agar-motility-assay
  path: data/assays/sim-semisolid-agar-motility-assay.yaml
  label: SIM semisolid agar stab bacterial motility assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/sim-semisolid-agar-motility-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:simmons-citrate-utilization-assay
  path: data/assays/simmons-citrate-utilization-assay.yaml
  label: Simmons citrate agar sole-carbon-source utilization assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/simmons-citrate-utilization-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:skim-milk-casein-hydrolysis-assay
  path: data/assays/skim-milk-casein-hydrolysis-assay.yaml
  label: Skim-milk agar extracellular caseinase/protease hydrolysis plate assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/skim-milk-casein-hydrolysis-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:soft-agar-swarming-motility-assay
  path: data/assays/soft-agar-swarming-motility-assay.yaml
  label: Soft-agar radial swarming motility plate assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/soft-agar-swarming-motility-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:starch-hydrolysis-iodine-assay
  path: data/assays/starch-hydrolysis-iodine-assay.yaml
  label: Starch agar Lugol's/Gram's iodine amylase hydrolysis assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/starch-hydrolysis-iodine-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:sudan-black-b-phb-granule-stain
  path: data/assays/sudan-black-b-phb-granule-stain.yaml
  label: Sudan Black B intracellular PHB granule staining assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/sudan-black-b-phb-granule-stain.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:temperature-growth-range-assay
  path: data/assays/temperature-growth-range-assay.yaml
  label: Multi-temperature microbial growth range assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/temperature-growth-range-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:tributyrin-lipase-hydrolysis-assay
  path: data/assays/tributyrin-lipase-hydrolysis-assay.yaml
  label: Modified tributyrin agar lipolytic/esterase clearance plate assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/tributyrin-lipase-hydrolysis-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:triple-sugar-iron-agar-assay
  path: data/assays/triple-sugar-iron-agar-assay.yaml
  label: Triple Sugar Iron (TSI) agar slant-and-butt fermentation, gas, and H2S assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/triple-sugar-iron-agar-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:tube-coagulase-plasma-assay
  path: data/assays/tube-coagulase-plasma-assay.yaml
  label: Tube coagulase rabbit-plasma clotting assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/tube-coagulase-plasma-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:uv-radiation-cfu-survival-assay
  path: data/assays/uv-radiation-cfu-survival-assay.yaml
  label: Artificial UVB (313 nm) dose-response microbial CFU survival assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/uv-radiation-cfu-survival-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:viable-plate-count-cfu-assay
  path: data/assays/viable-plate-count-cfu-assay.yaml
  label: Serial-dilution agar plate count (CFU) culturable enumeration assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/viable-plate-count-cfu-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:voges-proskauer-barritt-assay
  path: data/assays/voges-proskauer-barritt-assay.yaml
  label: Barritt's reagent (alpha-naphthol and KOH) Voges-Proskauer acetoin assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/voges-proskauer-barritt-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:water-activity-growth-tolerance-assay
  path: data/assays/water-activity-growth-tolerance-assay.yaml
  label: Controlled water-activity (aw) glycerol-amended agar radial growth tolerance
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/water-activity-growth-tolerance-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:ziehl-neelsen-acid-fast-stain
  path: data/assays/ziehl-neelsen-acid-fast-stain.yaml
  label: Ziehl-Neelsen hot carbol-fuchsin acid-fast microscopy assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/ziehl-neelsen-acid-fast-stain.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: selection:METPO:1000531
  path: curation/metpo-role-inventory.json
  selector: /rows/0
  label: pH phenotype with numerical limits
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000532
  path: curation/metpo-role-inventory.json
  selector: /rows/1
  label: salinity phenotype with numerical limits
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000533
  path: curation/metpo-role-inventory.json
  selector: /rows/2
  label: temperature phenotype with numerical limits
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000601
  path: curation/metpo-role-inventory.json
  selector: /rows/3
  label: oxygen preference
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000613
  path: curation/metpo-role-inventory.json
  selector: /rows/4
  label: temperature preference
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000629
  path: curation/metpo-role-inventory.json
  selector: /rows/5
  label: halophily preference
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000666
  path: curation/metpo-role-inventory.json
  selector: /rows/6
  label: cell shape
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000697
  path: curation/metpo-role-inventory.json
  selector: /rows/7
  label: gram stain
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000698
  path: curation/metpo-role-inventory.json
  selector: /rows/8
  label: gram positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000699
  path: curation/metpo-role-inventory.json
  selector: /rows/9
  label: gram negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000700
  path: curation/metpo-role-inventory.json
  selector: /rows/10
  label: gram variable
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000701
  path: curation/metpo-role-inventory.json
  selector: /rows/11
  label: motility
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000702
  path: curation/metpo-role-inventory.json
  selector: /rows/12
  label: motile
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000703
  path: curation/metpo-role-inventory.json
  selector: /rows/13
  label: non motile
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000870
  path: curation/metpo-role-inventory.json
  selector: /rows/14
  label: sporulation
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000871
  path: curation/metpo-role-inventory.json
  selector: /rows/15
  label: spore forming
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000872
  path: curation/metpo-role-inventory.json
  selector: /rows/16
  label: non-spore forming
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000881
  path: curation/metpo-role-inventory.json
  selector: /rows/17
  label: cell length
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000882
  path: curation/metpo-role-inventory.json
  selector: /rows/18
  label: cell width
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1003000
  path: curation/metpo-role-inventory.json
  selector: /rows/19
  label: pH growth preference
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1003021
  path: curation/metpo-role-inventory.json
  selector: /rows/20
  label: pigmentation
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005010
  path: curation/metpo-role-inventory.json
  selector: /rows/21
  label: indole test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005011
  path: curation/metpo-role-inventory.json
  selector: /rows/22
  label: indole test positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005012
  path: curation/metpo-role-inventory.json
  selector: /rows/23
  label: indole test negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005013
  path: curation/metpo-role-inventory.json
  selector: /rows/24
  label: methyl red test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005014
  path: curation/metpo-role-inventory.json
  selector: /rows/25
  label: methyl red test positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005015
  path: curation/metpo-role-inventory.json
  selector: /rows/26
  label: methyl red test negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005016
  path: curation/metpo-role-inventory.json
  selector: /rows/27
  label: Voges-Proskauer test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005017
  path: curation/metpo-role-inventory.json
  selector: /rows/28
  label: Voges-Proskauer test positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005018
  path: curation/metpo-role-inventory.json
  selector: /rows/29
  label: Voges-Proskauer test negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005025
  path: curation/metpo-role-inventory.json
  selector: /rows/30
  label: hemolysis
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005026
  path: curation/metpo-role-inventory.json
  selector: /rows/31
  label: hemolytic
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005027
  path: curation/metpo-role-inventory.json
  selector: /rows/32
  label: non-hemolytic
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005039
  path: curation/metpo-role-inventory.json
  selector: /rows/33
  label: nitrogen fixation
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007005
  path: curation/metpo-role-inventory.json
  selector: /rows/34
  label: flagellar arrangement
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007062
  path: curation/metpo-role-inventory.json
  selector: /rows/35
  label: colony morphology
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007070
  path: curation/metpo-role-inventory.json
  selector: /rows/36
  label: pressure tolerance
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007072
  path: curation/metpo-role-inventory.json
  selector: /rows/37
  label: radiation tolerance
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007073
  path: curation/metpo-role-inventory.json
  selector: /rows/38
  label: osmotic tolerance
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007074
  path: curation/metpo-role-inventory.json
  selector: /rows/39
  label: metal tolerance
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007076
  path: curation/metpo-role-inventory.json
  selector: /rows/40
  label: capsule presence
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007077
  path: curation/metpo-role-inventory.json
  selector: /rows/41
  label: biofilm formation capability
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007080
  path: curation/metpo-role-inventory.json
  selector: /rows/42
  label: catalase test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007081
  path: curation/metpo-role-inventory.json
  selector: /rows/43
  label: oxidase test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007082
  path: curation/metpo-role-inventory.json
  selector: /rows/44
  label: urease test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007083
  path: curation/metpo-role-inventory.json
  selector: /rows/45
  label: catalase positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007084
  path: curation/metpo-role-inventory.json
  selector: /rows/46
  label: catalase negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007085
  path: curation/metpo-role-inventory.json
  selector: /rows/47
  label: oxidase positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007086
  path: curation/metpo-role-inventory.json
  selector: /rows/48
  label: oxidase negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007087
  path: curation/metpo-role-inventory.json
  selector: /rows/49
  label: urease positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007088
  path: curation/metpo-role-inventory.json
  selector: /rows/50
  label: urease negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007089
  path: curation/metpo-role-inventory.json
  selector: /rows/51
  label: coagulase activity
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007090
  path: curation/metpo-role-inventory.json
  selector: /rows/52
  label: coagulase positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007091
  path: curation/metpo-role-inventory.json
  selector: /rows/53
  label: coagulase negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007092
  path: curation/metpo-role-inventory.json
  selector: /rows/54
  label: xerophilic phenotype
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000003
  path: curation/metpo-role-inventory.json
  selector: /rows/55
  label: builds acid from
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000004
  path: curation/metpo-role-inventory.json
  selector: /rows/56
  label: builds base from
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000005
  path: curation/metpo-role-inventory.json
  selector: /rows/57
  label: builds gas from
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000006
  path: curation/metpo-role-inventory.json
  selector: /rows/58
  label: uses as carbon source
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000011
  path: curation/metpo-role-inventory.json
  selector: /rows/59
  label: ferments
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000012
  path: curation/metpo-role-inventory.json
  selector: /rows/60
  label: uses for growth
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000013
  path: curation/metpo-role-inventory.json
  selector: /rows/61
  label: hydrolyzes
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000016
  path: curation/metpo-role-inventory.json
  selector: /rows/62
  label: oxidizes
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000017
  path: curation/metpo-role-inventory.json
  selector: /rows/63
  label: reduces
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000019
  path: curation/metpo-role-inventory.json
  selector: /rows/64
  label: uses for respiration
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000064
  path: curation/metpo-role-inventory.json
  selector: /rows/65
  label: tolerates
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000065
  path: curation/metpo-role-inventory.json
  selector: /rows/66
  label: does not tolerate
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000202
  path: curation/metpo-role-inventory.json
  selector: /rows/67
  label: produces
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000210
  path: curation/metpo-role-inventory.json
  selector: /rows/68
  label: accumulates
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000302
  path: curation/metpo-role-inventory.json
  selector: /rows/69
  label: shows activity of
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000517
  path: curation/metpo-role-inventory.json
  selector: /rows/70
  label: grows in
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
checks:
- check_id: just-check
  name: Native lint, schema, records, seed audit, and pytest gate
  status: passed
  required: true
  command: just check
  exit_code: 0
  expected_exit_code: 0
  summary: ruff passed, assaymech validate passed 87 records, seed_audit returned
    87/71/62/4, pytest 298 passed and 3 skipped.
  target_ids:
  - AssayMech:acetylene-reduction-nitrogenase-assay
  - AssayMech:agar-colony-morphology-pigmentation-assay
  - AssayMech:antimicrobial-time-kill-kinetic-assay
  - AssayMech:api-miniaturized-biochemical-panel-assay
  - AssayMech:atp-bioluminescence-viability-assay
  - AssayMech:auramine-o-fluorescence-acid-fast-stain
  - AssayMech:auxanographic-carbohydrate-assimilation-assay
  - AssayMech:bath-cell-surface-hydrophobicity-assay
  - AssayMech:bile-solubility-deoxycholate-assay
  - AssayMech:biolog-phenotype-microarray-assay
  - AssayMech:blood-agar-hemolysis-assay
  - AssayMech:broth-microdilution-mic-assay
  - AssayMech:camp-synergistic-hemolysis-assay
  - AssayMech:carbohydrate-fermentation-durham-assay
  - AssayMech:catalase-h2o2-slide-assay
  - AssayMech:checkerboard-antimicrobial-interaction-assay
  - AssayMech:christensen-urea-agar-urease-assay
  - AssayMech:chrome-azurol-s-siderophore-assay
  - AssayMech:cmc-congo-red-cellulase-assay
  - AssayMech:crystal-violet-microtiter-biofilm-assay
  - AssayMech:dnase-agar-hydrolysis-assay
  - AssayMech:double-agar-overlay-phage-plaque-assay
  - AssayMech:drop-collapse-biosurfactant-assay
  - AssayMech:emulsification-index-e24-biosurfactant-assay
  - AssayMech:esculin-hydrolysis-spot-assay
  - AssayMech:ethanol-stress-tolerance-assay
  - AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay
  - AssayMech:gelatin-liquefaction-hydrolysis-assay
  - AssayMech:gram-stain-microscopy
  - AssayMech:heavy-metal-mic-tolerance-assay
  - AssayMech:hippurate-hydrolysis-ninhydrin-assay
  - AssayMech:hugh-leifson-of-assay
  - AssayMech:hydrostatic-pressure-growth-assay
  - AssayMech:hyperosmotic-glucose-tolerance-assay
  - AssayMech:india-ink-capsule-stain
  - AssayMech:inorganic-phosphate-solubilization-assay
  - AssayMech:kirby-bauer-disk-diffusion-assay
  - AssayMech:koh-string-gram-type-assay
  - AssayMech:kovacs-reagent-indole-assay
  - AssayMech:lead-acetate-h2s-production-assay
  - AssayMech:live-dead-syto9-pi-membrane-integrity-assay
  - AssayMech:macconkey-lactose-differential-agar-assay
  - AssayMech:mannitol-salt-agar-assay
  - AssayMech:methyl-red-broth-assay
  - AssayMech:moeller-ornithine-decarboxylase-assay
  - AssayMech:most-probable-number-microplate-assay
  - AssayMech:nacl-salinity-growth-tolerance-assay
  - AssayMech:negative-stain-tem-flagellar-morphology
  - AssayMech:nessler-ammonia-production-assay
  - AssayMech:nitrate-reduction-broth-assay
  - AssayMech:oil-spreading-biosurfactant-assay
  - AssayMech:onpg-beta-galactosidase-assay
  - AssayMech:optical-density-od600-growth-assay
  - AssayMech:oxidase-tmpd-filter-paper-assay
  - AssayMech:pectinase-iodine-plate-assay
  - AssayMech:ph-growth-range-assay
  - AssayMech:picric-acid-hcn-production-assay
  - AssayMech:polygalacturonase-dns-reducing-sugar-assay
  - AssayMech:resazurin-microplate-viability-assay
  - AssayMech:salkowski-colorimetric-iaa-assay
  - AssayMech:schaeffer-fulton-endospore-stain
  - AssayMech:sem-cell-and-colony-morphometry
  - AssayMech:semisolid-agar-oxygen-requirement-assay
  - AssayMech:sim-semisolid-agar-motility-assay
  - AssayMech:simmons-citrate-utilization-assay
  - AssayMech:skim-milk-casein-hydrolysis-assay
  - AssayMech:soft-agar-swarming-motility-assay
  - AssayMech:starch-hydrolysis-iodine-assay
  - AssayMech:sudan-black-b-phb-granule-stain
  - AssayMech:temperature-growth-range-assay
  - AssayMech:tributyrin-lipase-hydrolysis-assay
  - AssayMech:triple-sugar-iron-agar-assay
  - AssayMech:tube-coagulase-plasma-assay
  - AssayMech:uv-radiation-cfu-survival-assay
  - AssayMech:viable-plate-count-cfu-assay
  - AssayMech:voges-proskauer-barritt-assay
  - AssayMech:water-activity-growth-tolerance-assay
  - AssayMech:ziehl-neelsen-acid-fast-stain
  - selection:METPO:1000531
  - selection:METPO:1000532
  - selection:METPO:1000533
  - selection:METPO:1000601
  - selection:METPO:1000613
  - selection:METPO:1000629
  - selection:METPO:1000666
  - selection:METPO:1000697
  - selection:METPO:1000698
  - selection:METPO:1000699
  - selection:METPO:1000700
  - selection:METPO:1000701
  - selection:METPO:1000702
  - selection:METPO:1000703
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1005010
  - selection:METPO:1005011
  - selection:METPO:1005012
  - selection:METPO:1005013
  - selection:METPO:1005014
  - selection:METPO:1005015
  - selection:METPO:1005016
  - selection:METPO:1005017
  - selection:METPO:1005018
  - selection:METPO:1005025
  - selection:METPO:1005026
  - selection:METPO:1005027
  - selection:METPO:1005039
  - selection:METPO:1007005
  - selection:METPO:1007062
  - selection:METPO:1007070
  - selection:METPO:1007072
  - selection:METPO:1007073
  - selection:METPO:1007074
  - selection:METPO:1007076
  - selection:METPO:1007077
  - selection:METPO:1007080
  - selection:METPO:1007081
  - selection:METPO:1007082
  - selection:METPO:1007083
  - selection:METPO:1007084
  - selection:METPO:1007085
  - selection:METPO:1007086
  - selection:METPO:1007087
  - selection:METPO:1007088
  - selection:METPO:1007089
  - selection:METPO:1007090
  - selection:METPO:1007091
  - selection:METPO:1007092
  - selection:METPO:2000003
  - selection:METPO:2000004
  - selection:METPO:2000005
  - selection:METPO:2000006
  - selection:METPO:2000011
  - selection:METPO:2000012
  - selection:METPO:2000013
  - selection:METPO:2000016
  - selection:METPO:2000017
  - selection:METPO:2000019
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  evidence_ids:
  - native-gate-97c58ad
- check_id: just-check-vendored
  name: Governed vendored artifact sync verification
  status: passed
  required: true
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  summary: All 22 governed artifacts matched the pinned claw revision.
  target_ids:
  - AssayMech:acetylene-reduction-nitrogenase-assay
  - AssayMech:agar-colony-morphology-pigmentation-assay
  - AssayMech:antimicrobial-time-kill-kinetic-assay
  - AssayMech:api-miniaturized-biochemical-panel-assay
  - AssayMech:atp-bioluminescence-viability-assay
  - AssayMech:auramine-o-fluorescence-acid-fast-stain
  - AssayMech:auxanographic-carbohydrate-assimilation-assay
  - AssayMech:bath-cell-surface-hydrophobicity-assay
  - AssayMech:bile-solubility-deoxycholate-assay
  - AssayMech:biolog-phenotype-microarray-assay
  - AssayMech:blood-agar-hemolysis-assay
  - AssayMech:broth-microdilution-mic-assay
  - AssayMech:camp-synergistic-hemolysis-assay
  - AssayMech:carbohydrate-fermentation-durham-assay
  - AssayMech:catalase-h2o2-slide-assay
  - AssayMech:checkerboard-antimicrobial-interaction-assay
  - AssayMech:christensen-urea-agar-urease-assay
  - AssayMech:chrome-azurol-s-siderophore-assay
  - AssayMech:cmc-congo-red-cellulase-assay
  - AssayMech:crystal-violet-microtiter-biofilm-assay
  - AssayMech:dnase-agar-hydrolysis-assay
  - AssayMech:double-agar-overlay-phage-plaque-assay
  - AssayMech:drop-collapse-biosurfactant-assay
  - AssayMech:emulsification-index-e24-biosurfactant-assay
  - AssayMech:esculin-hydrolysis-spot-assay
  - AssayMech:ethanol-stress-tolerance-assay
  - AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay
  - AssayMech:gelatin-liquefaction-hydrolysis-assay
  - AssayMech:gram-stain-microscopy
  - AssayMech:heavy-metal-mic-tolerance-assay
  - AssayMech:hippurate-hydrolysis-ninhydrin-assay
  - AssayMech:hugh-leifson-of-assay
  - AssayMech:hydrostatic-pressure-growth-assay
  - AssayMech:hyperosmotic-glucose-tolerance-assay
  - AssayMech:india-ink-capsule-stain
  - AssayMech:inorganic-phosphate-solubilization-assay
  - AssayMech:kirby-bauer-disk-diffusion-assay
  - AssayMech:koh-string-gram-type-assay
  - AssayMech:kovacs-reagent-indole-assay
  - AssayMech:lead-acetate-h2s-production-assay
  - AssayMech:live-dead-syto9-pi-membrane-integrity-assay
  - AssayMech:macconkey-lactose-differential-agar-assay
  - AssayMech:mannitol-salt-agar-assay
  - AssayMech:methyl-red-broth-assay
  - AssayMech:moeller-ornithine-decarboxylase-assay
  - AssayMech:most-probable-number-microplate-assay
  - AssayMech:nacl-salinity-growth-tolerance-assay
  - AssayMech:negative-stain-tem-flagellar-morphology
  - AssayMech:nessler-ammonia-production-assay
  - AssayMech:nitrate-reduction-broth-assay
  - AssayMech:oil-spreading-biosurfactant-assay
  - AssayMech:onpg-beta-galactosidase-assay
  - AssayMech:optical-density-od600-growth-assay
  - AssayMech:oxidase-tmpd-filter-paper-assay
  - AssayMech:pectinase-iodine-plate-assay
  - AssayMech:ph-growth-range-assay
  - AssayMech:picric-acid-hcn-production-assay
  - AssayMech:polygalacturonase-dns-reducing-sugar-assay
  - AssayMech:resazurin-microplate-viability-assay
  - AssayMech:salkowski-colorimetric-iaa-assay
  - AssayMech:schaeffer-fulton-endospore-stain
  - AssayMech:sem-cell-and-colony-morphometry
  - AssayMech:semisolid-agar-oxygen-requirement-assay
  - AssayMech:sim-semisolid-agar-motility-assay
  - AssayMech:simmons-citrate-utilization-assay
  - AssayMech:skim-milk-casein-hydrolysis-assay
  - AssayMech:soft-agar-swarming-motility-assay
  - AssayMech:starch-hydrolysis-iodine-assay
  - AssayMech:sudan-black-b-phb-granule-stain
  - AssayMech:temperature-growth-range-assay
  - AssayMech:tributyrin-lipase-hydrolysis-assay
  - AssayMech:triple-sugar-iron-agar-assay
  - AssayMech:tube-coagulase-plasma-assay
  - AssayMech:uv-radiation-cfu-survival-assay
  - AssayMech:viable-plate-count-cfu-assay
  - AssayMech:voges-proskauer-barritt-assay
  - AssayMech:water-activity-growth-tolerance-assay
  - AssayMech:ziehl-neelsen-acid-fast-stain
  - selection:METPO:1000531
  - selection:METPO:1000532
  - selection:METPO:1000533
  - selection:METPO:1000601
  - selection:METPO:1000613
  - selection:METPO:1000629
  - selection:METPO:1000666
  - selection:METPO:1000697
  - selection:METPO:1000698
  - selection:METPO:1000699
  - selection:METPO:1000700
  - selection:METPO:1000701
  - selection:METPO:1000702
  - selection:METPO:1000703
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1005010
  - selection:METPO:1005011
  - selection:METPO:1005012
  - selection:METPO:1005013
  - selection:METPO:1005014
  - selection:METPO:1005015
  - selection:METPO:1005016
  - selection:METPO:1005017
  - selection:METPO:1005018
  - selection:METPO:1005025
  - selection:METPO:1005026
  - selection:METPO:1005027
  - selection:METPO:1005039
  - selection:METPO:1007005
  - selection:METPO:1007062
  - selection:METPO:1007070
  - selection:METPO:1007072
  - selection:METPO:1007073
  - selection:METPO:1007074
  - selection:METPO:1007076
  - selection:METPO:1007077
  - selection:METPO:1007080
  - selection:METPO:1007081
  - selection:METPO:1007082
  - selection:METPO:1007083
  - selection:METPO:1007084
  - selection:METPO:1007085
  - selection:METPO:1007086
  - selection:METPO:1007087
  - selection:METPO:1007088
  - selection:METPO:1007089
  - selection:METPO:1007090
  - selection:METPO:1007091
  - selection:METPO:1007092
  - selection:METPO:2000003
  - selection:METPO:2000004
  - selection:METPO:2000005
  - selection:METPO:2000006
  - selection:METPO:2000011
  - selection:METPO:2000012
  - selection:METPO:2000013
  - selection:METPO:2000016
  - selection:METPO:2000017
  - selection:METPO:2000019
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  evidence_ids:
  - vendored-and-template-gates
- check_id: just-check-template
  name: Template decisions and workflow profile validation
  status: passed
  required: true
  command: just check-template
  exit_code: 0
  expected_exit_code: 0
  summary: Template status=current and inert workflow profile valid.
  target_ids:
  - AssayMech:acetylene-reduction-nitrogenase-assay
  - AssayMech:agar-colony-morphology-pigmentation-assay
  - AssayMech:antimicrobial-time-kill-kinetic-assay
  - AssayMech:api-miniaturized-biochemical-panel-assay
  - AssayMech:atp-bioluminescence-viability-assay
  - AssayMech:auramine-o-fluorescence-acid-fast-stain
  - AssayMech:auxanographic-carbohydrate-assimilation-assay
  - AssayMech:bath-cell-surface-hydrophobicity-assay
  - AssayMech:bile-solubility-deoxycholate-assay
  - AssayMech:biolog-phenotype-microarray-assay
  - AssayMech:blood-agar-hemolysis-assay
  - AssayMech:broth-microdilution-mic-assay
  - AssayMech:camp-synergistic-hemolysis-assay
  - AssayMech:carbohydrate-fermentation-durham-assay
  - AssayMech:catalase-h2o2-slide-assay
  - AssayMech:checkerboard-antimicrobial-interaction-assay
  - AssayMech:christensen-urea-agar-urease-assay
  - AssayMech:chrome-azurol-s-siderophore-assay
  - AssayMech:cmc-congo-red-cellulase-assay
  - AssayMech:crystal-violet-microtiter-biofilm-assay
  - AssayMech:dnase-agar-hydrolysis-assay
  - AssayMech:double-agar-overlay-phage-plaque-assay
  - AssayMech:drop-collapse-biosurfactant-assay
  - AssayMech:emulsification-index-e24-biosurfactant-assay
  - AssayMech:esculin-hydrolysis-spot-assay
  - AssayMech:ethanol-stress-tolerance-assay
  - AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay
  - AssayMech:gelatin-liquefaction-hydrolysis-assay
  - AssayMech:gram-stain-microscopy
  - AssayMech:heavy-metal-mic-tolerance-assay
  - AssayMech:hippurate-hydrolysis-ninhydrin-assay
  - AssayMech:hugh-leifson-of-assay
  - AssayMech:hydrostatic-pressure-growth-assay
  - AssayMech:hyperosmotic-glucose-tolerance-assay
  - AssayMech:india-ink-capsule-stain
  - AssayMech:inorganic-phosphate-solubilization-assay
  - AssayMech:kirby-bauer-disk-diffusion-assay
  - AssayMech:koh-string-gram-type-assay
  - AssayMech:kovacs-reagent-indole-assay
  - AssayMech:lead-acetate-h2s-production-assay
  - AssayMech:live-dead-syto9-pi-membrane-integrity-assay
  - AssayMech:macconkey-lactose-differential-agar-assay
  - AssayMech:mannitol-salt-agar-assay
  - AssayMech:methyl-red-broth-assay
  - AssayMech:moeller-ornithine-decarboxylase-assay
  - AssayMech:most-probable-number-microplate-assay
  - AssayMech:nacl-salinity-growth-tolerance-assay
  - AssayMech:negative-stain-tem-flagellar-morphology
  - AssayMech:nessler-ammonia-production-assay
  - AssayMech:nitrate-reduction-broth-assay
  - AssayMech:oil-spreading-biosurfactant-assay
  - AssayMech:onpg-beta-galactosidase-assay
  - AssayMech:optical-density-od600-growth-assay
  - AssayMech:oxidase-tmpd-filter-paper-assay
  - AssayMech:pectinase-iodine-plate-assay
  - AssayMech:ph-growth-range-assay
  - AssayMech:picric-acid-hcn-production-assay
  - AssayMech:polygalacturonase-dns-reducing-sugar-assay
  - AssayMech:resazurin-microplate-viability-assay
  - AssayMech:salkowski-colorimetric-iaa-assay
  - AssayMech:schaeffer-fulton-endospore-stain
  - AssayMech:sem-cell-and-colony-morphometry
  - AssayMech:semisolid-agar-oxygen-requirement-assay
  - AssayMech:sim-semisolid-agar-motility-assay
  - AssayMech:simmons-citrate-utilization-assay
  - AssayMech:skim-milk-casein-hydrolysis-assay
  - AssayMech:soft-agar-swarming-motility-assay
  - AssayMech:starch-hydrolysis-iodine-assay
  - AssayMech:sudan-black-b-phb-granule-stain
  - AssayMech:temperature-growth-range-assay
  - AssayMech:tributyrin-lipase-hydrolysis-assay
  - AssayMech:triple-sugar-iron-agar-assay
  - AssayMech:tube-coagulase-plasma-assay
  - AssayMech:uv-radiation-cfu-survival-assay
  - AssayMech:viable-plate-count-cfu-assay
  - AssayMech:voges-proskauer-barritt-assay
  - AssayMech:water-activity-growth-tolerance-assay
  - AssayMech:ziehl-neelsen-acid-fast-stain
  - selection:METPO:1000531
  - selection:METPO:1000532
  - selection:METPO:1000533
  - selection:METPO:1000601
  - selection:METPO:1000613
  - selection:METPO:1000629
  - selection:METPO:1000666
  - selection:METPO:1000697
  - selection:METPO:1000698
  - selection:METPO:1000699
  - selection:METPO:1000700
  - selection:METPO:1000701
  - selection:METPO:1000702
  - selection:METPO:1000703
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1005010
  - selection:METPO:1005011
  - selection:METPO:1005012
  - selection:METPO:1005013
  - selection:METPO:1005014
  - selection:METPO:1005015
  - selection:METPO:1005016
  - selection:METPO:1005017
  - selection:METPO:1005018
  - selection:METPO:1005025
  - selection:METPO:1005026
  - selection:METPO:1005027
  - selection:METPO:1005039
  - selection:METPO:1007005
  - selection:METPO:1007062
  - selection:METPO:1007070
  - selection:METPO:1007072
  - selection:METPO:1007073
  - selection:METPO:1007074
  - selection:METPO:1007076
  - selection:METPO:1007077
  - selection:METPO:1007080
  - selection:METPO:1007081
  - selection:METPO:1007082
  - selection:METPO:1007083
  - selection:METPO:1007084
  - selection:METPO:1007085
  - selection:METPO:1007086
  - selection:METPO:1007087
  - selection:METPO:1007088
  - selection:METPO:1007089
  - selection:METPO:1007090
  - selection:METPO:1007091
  - selection:METPO:1007092
  - selection:METPO:2000003
  - selection:METPO:2000004
  - selection:METPO:2000005
  - selection:METPO:2000006
  - selection:METPO:2000011
  - selection:METPO:2000012
  - selection:METPO:2000013
  - selection:METPO:2000016
  - selection:METPO:2000017
  - selection:METPO:2000019
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  evidence_ids:
  - vendored-and-template-gates
- check_id: site-build-and-check
  name: Static catalogue build and integrity verification
  status: passed
  required: true
  command: just build-site && just check-site
  exit_code: 0
  expected_exit_code: 0
  summary: Built 88 pages for 87 assay records with valid bound file hashes and local
    links/fragments.
  target_ids:
  - AssayMech:acetylene-reduction-nitrogenase-assay
  - AssayMech:agar-colony-morphology-pigmentation-assay
  - AssayMech:antimicrobial-time-kill-kinetic-assay
  - AssayMech:api-miniaturized-biochemical-panel-assay
  - AssayMech:atp-bioluminescence-viability-assay
  - AssayMech:auramine-o-fluorescence-acid-fast-stain
  - AssayMech:auxanographic-carbohydrate-assimilation-assay
  - AssayMech:bath-cell-surface-hydrophobicity-assay
  - AssayMech:bile-solubility-deoxycholate-assay
  - AssayMech:biolog-phenotype-microarray-assay
  - AssayMech:blood-agar-hemolysis-assay
  - AssayMech:broth-microdilution-mic-assay
  - AssayMech:camp-synergistic-hemolysis-assay
  - AssayMech:carbohydrate-fermentation-durham-assay
  - AssayMech:catalase-h2o2-slide-assay
  - AssayMech:checkerboard-antimicrobial-interaction-assay
  - AssayMech:christensen-urea-agar-urease-assay
  - AssayMech:chrome-azurol-s-siderophore-assay
  - AssayMech:cmc-congo-red-cellulase-assay
  - AssayMech:crystal-violet-microtiter-biofilm-assay
  - AssayMech:dnase-agar-hydrolysis-assay
  - AssayMech:double-agar-overlay-phage-plaque-assay
  - AssayMech:drop-collapse-biosurfactant-assay
  - AssayMech:emulsification-index-e24-biosurfactant-assay
  - AssayMech:esculin-hydrolysis-spot-assay
  - AssayMech:ethanol-stress-tolerance-assay
  - AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay
  - AssayMech:gelatin-liquefaction-hydrolysis-assay
  - AssayMech:gram-stain-microscopy
  - AssayMech:heavy-metal-mic-tolerance-assay
  - AssayMech:hippurate-hydrolysis-ninhydrin-assay
  - AssayMech:hugh-leifson-of-assay
  - AssayMech:hydrostatic-pressure-growth-assay
  - AssayMech:hyperosmotic-glucose-tolerance-assay
  - AssayMech:india-ink-capsule-stain
  - AssayMech:inorganic-phosphate-solubilization-assay
  - AssayMech:kirby-bauer-disk-diffusion-assay
  - AssayMech:koh-string-gram-type-assay
  - AssayMech:kovacs-reagent-indole-assay
  - AssayMech:lead-acetate-h2s-production-assay
  - AssayMech:live-dead-syto9-pi-membrane-integrity-assay
  - AssayMech:macconkey-lactose-differential-agar-assay
  - AssayMech:mannitol-salt-agar-assay
  - AssayMech:methyl-red-broth-assay
  - AssayMech:moeller-ornithine-decarboxylase-assay
  - AssayMech:most-probable-number-microplate-assay
  - AssayMech:nacl-salinity-growth-tolerance-assay
  - AssayMech:negative-stain-tem-flagellar-morphology
  - AssayMech:nessler-ammonia-production-assay
  - AssayMech:nitrate-reduction-broth-assay
  - AssayMech:oil-spreading-biosurfactant-assay
  - AssayMech:onpg-beta-galactosidase-assay
  - AssayMech:optical-density-od600-growth-assay
  - AssayMech:oxidase-tmpd-filter-paper-assay
  - AssayMech:pectinase-iodine-plate-assay
  - AssayMech:ph-growth-range-assay
  - AssayMech:picric-acid-hcn-production-assay
  - AssayMech:polygalacturonase-dns-reducing-sugar-assay
  - AssayMech:resazurin-microplate-viability-assay
  - AssayMech:salkowski-colorimetric-iaa-assay
  - AssayMech:schaeffer-fulton-endospore-stain
  - AssayMech:sem-cell-and-colony-morphometry
  - AssayMech:semisolid-agar-oxygen-requirement-assay
  - AssayMech:sim-semisolid-agar-motility-assay
  - AssayMech:simmons-citrate-utilization-assay
  - AssayMech:skim-milk-casein-hydrolysis-assay
  - AssayMech:soft-agar-swarming-motility-assay
  - AssayMech:starch-hydrolysis-iodine-assay
  - AssayMech:sudan-black-b-phb-granule-stain
  - AssayMech:temperature-growth-range-assay
  - AssayMech:tributyrin-lipase-hydrolysis-assay
  - AssayMech:triple-sugar-iron-agar-assay
  - AssayMech:tube-coagulase-plasma-assay
  - AssayMech:uv-radiation-cfu-survival-assay
  - AssayMech:viable-plate-count-cfu-assay
  - AssayMech:voges-proskauer-barritt-assay
  - AssayMech:water-activity-growth-tolerance-assay
  - AssayMech:ziehl-neelsen-acid-fast-stain
  evidence_ids:
  - site-build-check-97c58ad
- check_id: audit-mutation-proof
  name: Fresh-process mutation proofs for hardened seed_audit.py guards
  status: passed
  required: false
  command: .venv/bin/python .temp/agy-20261210-microbio/run_remediation_mutation_proof.py
  exit_code: 0
  expected_exit_code: 0
  summary: All 6 fresh-process seed_audit.py mutation proofs failed their regression
    tests without their guards.
  target_ids:
  - AssayMech:acetylene-reduction-nitrogenase-assay
  - AssayMech:agar-colony-morphology-pigmentation-assay
  - AssayMech:antimicrobial-time-kill-kinetic-assay
  - AssayMech:api-miniaturized-biochemical-panel-assay
  - AssayMech:atp-bioluminescence-viability-assay
  - AssayMech:auramine-o-fluorescence-acid-fast-stain
  - AssayMech:auxanographic-carbohydrate-assimilation-assay
  - AssayMech:bath-cell-surface-hydrophobicity-assay
  - AssayMech:bile-solubility-deoxycholate-assay
  - AssayMech:biolog-phenotype-microarray-assay
  - AssayMech:blood-agar-hemolysis-assay
  - AssayMech:broth-microdilution-mic-assay
  - AssayMech:camp-synergistic-hemolysis-assay
  - AssayMech:carbohydrate-fermentation-durham-assay
  - AssayMech:catalase-h2o2-slide-assay
  - AssayMech:checkerboard-antimicrobial-interaction-assay
  - AssayMech:christensen-urea-agar-urease-assay
  - AssayMech:chrome-azurol-s-siderophore-assay
  - AssayMech:cmc-congo-red-cellulase-assay
  - AssayMech:crystal-violet-microtiter-biofilm-assay
  - AssayMech:dnase-agar-hydrolysis-assay
  - AssayMech:double-agar-overlay-phage-plaque-assay
  - AssayMech:drop-collapse-biosurfactant-assay
  - AssayMech:emulsification-index-e24-biosurfactant-assay
  - AssayMech:esculin-hydrolysis-spot-assay
  - AssayMech:ethanol-stress-tolerance-assay
  - AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay
  - AssayMech:gelatin-liquefaction-hydrolysis-assay
  - AssayMech:gram-stain-microscopy
  - AssayMech:heavy-metal-mic-tolerance-assay
  - AssayMech:hippurate-hydrolysis-ninhydrin-assay
  - AssayMech:hugh-leifson-of-assay
  - AssayMech:hydrostatic-pressure-growth-assay
  - AssayMech:hyperosmotic-glucose-tolerance-assay
  - AssayMech:india-ink-capsule-stain
  - AssayMech:inorganic-phosphate-solubilization-assay
  - AssayMech:kirby-bauer-disk-diffusion-assay
  - AssayMech:koh-string-gram-type-assay
  - AssayMech:kovacs-reagent-indole-assay
  - AssayMech:lead-acetate-h2s-production-assay
  - AssayMech:live-dead-syto9-pi-membrane-integrity-assay
  - AssayMech:macconkey-lactose-differential-agar-assay
  - AssayMech:mannitol-salt-agar-assay
  - AssayMech:methyl-red-broth-assay
  - AssayMech:moeller-ornithine-decarboxylase-assay
  - AssayMech:most-probable-number-microplate-assay
  - AssayMech:nacl-salinity-growth-tolerance-assay
  - AssayMech:negative-stain-tem-flagellar-morphology
  - AssayMech:nessler-ammonia-production-assay
  - AssayMech:nitrate-reduction-broth-assay
  - AssayMech:oil-spreading-biosurfactant-assay
  - AssayMech:onpg-beta-galactosidase-assay
  - AssayMech:optical-density-od600-growth-assay
  - AssayMech:oxidase-tmpd-filter-paper-assay
  - AssayMech:pectinase-iodine-plate-assay
  - AssayMech:ph-growth-range-assay
  - AssayMech:picric-acid-hcn-production-assay
  - AssayMech:polygalacturonase-dns-reducing-sugar-assay
  - AssayMech:resazurin-microplate-viability-assay
  - AssayMech:salkowski-colorimetric-iaa-assay
  - AssayMech:schaeffer-fulton-endospore-stain
  - AssayMech:sem-cell-and-colony-morphometry
  - AssayMech:semisolid-agar-oxygen-requirement-assay
  - AssayMech:sim-semisolid-agar-motility-assay
  - AssayMech:simmons-citrate-utilization-assay
  - AssayMech:skim-milk-casein-hydrolysis-assay
  - AssayMech:soft-agar-swarming-motility-assay
  - AssayMech:starch-hydrolysis-iodine-assay
  - AssayMech:sudan-black-b-phb-granule-stain
  - AssayMech:temperature-growth-range-assay
  - AssayMech:tributyrin-lipase-hydrolysis-assay
  - AssayMech:triple-sugar-iron-agar-assay
  - AssayMech:tube-coagulase-plasma-assay
  - AssayMech:uv-radiation-cfu-survival-assay
  - AssayMech:viable-plate-count-cfu-assay
  - AssayMech:voges-proskauer-barritt-assay
  - AssayMech:water-activity-growth-tolerance-assay
  - AssayMech:ziehl-neelsen-acid-fast-stain
  - selection:METPO:1000531
  - selection:METPO:1000532
  - selection:METPO:1000533
  - selection:METPO:1000601
  - selection:METPO:1000613
  - selection:METPO:1000629
  - selection:METPO:1000666
  - selection:METPO:1000697
  - selection:METPO:1000698
  - selection:METPO:1000699
  - selection:METPO:1000700
  - selection:METPO:1000701
  - selection:METPO:1000702
  - selection:METPO:1000703
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1005010
  - selection:METPO:1005011
  - selection:METPO:1005012
  - selection:METPO:1005013
  - selection:METPO:1005014
  - selection:METPO:1005015
  - selection:METPO:1005016
  - selection:METPO:1005017
  - selection:METPO:1005018
  - selection:METPO:1005025
  - selection:METPO:1005026
  - selection:METPO:1005027
  - selection:METPO:1005039
  - selection:METPO:1007005
  - selection:METPO:1007062
  - selection:METPO:1007070
  - selection:METPO:1007072
  - selection:METPO:1007073
  - selection:METPO:1007074
  - selection:METPO:1007076
  - selection:METPO:1007077
  - selection:METPO:1007080
  - selection:METPO:1007081
  - selection:METPO:1007082
  - selection:METPO:1007083
  - selection:METPO:1007084
  - selection:METPO:1007085
  - selection:METPO:1007086
  - selection:METPO:1007087
  - selection:METPO:1007088
  - selection:METPO:1007089
  - selection:METPO:1007090
  - selection:METPO:1007091
  - selection:METPO:1007092
  - selection:METPO:2000003
  - selection:METPO:2000004
  - selection:METPO:2000005
  - selection:METPO:2000006
  - selection:METPO:2000011
  - selection:METPO:2000012
  - selection:METPO:2000013
  - selection:METPO:2000016
  - selection:METPO:2000017
  - selection:METPO:2000019
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  evidence_ids:
  - audit-mutation-proofs
evidence:
- evidence_id: src-acs2020
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7644846/
  locator: PMCID PMC7644846; DOI 10.3389/fmicb.2020.594868; projection curation/sources/acs2020.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC7644846, 82403 bytes, license CC-BY-4.0)
    against cited xml:#<id> sections, tables, permissions, and projection curation/sources/acs2020.json.
  snapshot_sha256: 4b8af1a463d0c59ba324d7231488d66f4ebe5529295487d4251a4da20271c04c
- evidence_id: src-akindolire2025
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12043392/
  locator: PMCID PMC12043392; DOI 10.1155/ijm/2208124; projection curation/sources/akindolire2025.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC12043392, 135020 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/akindolire2025.json.
  snapshot_sha256: 67d1b0655fc924a0b0445146c8820286069502da521621647d5ec5af7a635661
- evidence_id: src-andersen2024
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC11253283/
  locator: PMCID PMC11253283; DOI 10.1016/j.bioflm.2024.100207; projection curation/sources/andersen2024.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC11253283, 62742 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/andersen2024.json.
  snapshot_sha256: 5b18bb1bc620282f5b9ffbcfaa3801f70d094cb4ac935ebffdc1f4cd2a762d3e
- evidence_id: src-aragosa2021
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC8200220/
  locator: PMCID PMC8200220; DOI 10.3390/polym13111870; projection curation/sources/aragosa2021.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC8200220, 101376 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/aragosa2021.json.
  snapshot_sha256: 4d830750f82277ae0e6fedd10cdcb1765f6eafc0c16c0cd80af03ac7a96832d3
- evidence_id: src-arroyo2017
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5493863/
  locator: PMCID PMC5493863; DOI 10.1186/s12879-017-2562-y; projection curation/sources/arroyo2017.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC5493863, 55587 bytes, license CC-BY-4.0)
    against cited xml:#<id> sections, tables, permissions, and projection curation/sources/arroyo2017.json.
  snapshot_sha256: 0fc1c82eefd41fd55c16d9f1375ecc656b090305cb39918bc932331689beb535
- evidence_id: src-banting2016
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4984289/
  locator: PMCID PMC4984289; DOI 10.1128/AEM.00077-16; projection curation/sources/banting2016.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC4984289, 207670 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/banting2016.json.
  snapshot_sha256: c9baf2ad7b8546b3a6e3a44c8af56f29b4d5ccd6e03b15696a73d87ac46f244e
- evidence_id: src-barham2026
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13609909/
  locator: PMCID PMC13609909; DOI 10.1099/ijsem.0.007296; projection curation/sources/barham2026.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC13609909, 101743 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/barham2026.json.
  snapshot_sha256: 91988dee311c6ad3085a93f67894f08b148fda069a45406e7984fa7bae1da662
- evidence_id: src-bellio2021
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC8563647/
  locator: PMCID PMC8563647; DOI 10.1016/j.mex.2021.101543; projection curation/sources/bellio2021.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC8563647, 37594 bytes, license CC-BY-4.0)
    against cited xml:#<id> sections, tables, permissions, and projection curation/sources/bellio2021.json.
  snapshot_sha256: 71bf717a06c2018bc6cf7e8b92d7547550dc86e694e2950ae18467cd0bab9eb3
- evidence_id: src-bitew2023
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10590766/
  locator: PMCID PMC10590766; DOI 10.1016/j.btre.2023.e00815; projection curation/sources/bitew2023.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC10590766, 194546 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/bitew2023.json.
  snapshot_sha256: b632c879fad795044faa9433df4e1e2096a0e21d43e461d2d95256258b55d826
- evidence_id: src-brito2020
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7793946/
  locator: PMCID PMC7793946; DOI 10.3389/fmicb.2020.588605; projection curation/sources/brito2020.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC7793946, 253316 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/brito2020.json.
  snapshot_sha256: 46688bb506aa5a49fb6541d5840a8181b7feea55cd57186366c1dc0da2bd327b
- evidence_id: src-carrazcopalafox2018
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6318097/
  locator: PMCID PMC6318097; DOI 10.1016/j.mex.2018.01.004; projection curation/sources/carrazcopalafox2018.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC6318097, 58778 bytes, license CC-BY-4.0)
    against cited xml:#<id> sections, tables, permissions, and projection curation/sources/carrazcopalafox2018.json.
  snapshot_sha256: 26d6b8fae15836577b8e8499d8f26a9e9bbcaea97f69c39275aea0572346ce1c
- evidence_id: src-chakma2025
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12674966/
  locator: PMCID PMC12674966; DOI 10.1111/1758-2229.70252; projection curation/sources/chakma2025.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC12674966, 119333 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/chakma2025.json.
  snapshot_sha256: af3a961d40bf36ff5459462ef3847bcbcbf4399002b97abbf2d9bd0494cee007
- evidence_id: src-dai2020
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7385192/
  locator: PMCID PMC7385192; DOI 10.3389/fmicb.2020.01539; projection curation/sources/dai2020.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC7385192, 116949 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/dai2020.json.
  snapshot_sha256: f959853e262dc7370f9d3616fd9aaddb114ac7d2110f2862708e5cd2bd6c2bd7
- evidence_id: src-duranramirez2022
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC8980526/
  locator: PMCID PMC8980526; DOI 10.3389/fcimb.2022.859093; projection curation/sources/duranramirez2022.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC8980526, 139373 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/duranramirez2022.json.
  snapshot_sha256: d71bb686bfb11bd4d194cddffff290636c195c8c33fc3398d209f3c8ae2f2f72
- evidence_id: src-dzodanu2019
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6481031/
  locator: PMCID PMC6481031; DOI 10.1155/2019/4091937; projection curation/sources/dzodanu2019.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC6481031, 63118 bytes, license CC-BY-4.0)
    against cited xml:#<id> sections, tables, permissions, and projection curation/sources/dzodanu2019.json.
  snapshot_sha256: fd9abb26bd9c5a12080a0b964b1921bed589fb7ea590bb818edbf8af0ed002c4
- evidence_id: src-foerster2016
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5027106/
  locator: PMCID PMC5027106; DOI 10.1186/s12866-016-0838-9; projection curation/sources/foerster2016.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC5027106, 104453 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/foerster2016.json.
  snapshot_sha256: 473775089befb4a373d916f73bbe2e6651b46212595a4eaa1b668820cd40ffd5
- evidence_id: src-fulweiler2015
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4428210/
  locator: PMCID PMC4428210; DOI 10.3389/fmicb.2015.00418; projection curation/sources/fulweiler2015.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC4428210, 117924 bytes, license
    CC BY (version unstated; rights_note retained)) against cited xml:#<id> sections,
    tables, permissions, and projection curation/sources/fulweiler2015.json.
  snapshot_sha256: ce8ffce22e8cf59b9c77055f1d51b111fd76a1f0379c950c477f16ba279c7802
- evidence_id: src-guardadofierros2024
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC11212217/
  locator: PMCID PMC11212217; DOI 10.3389/fpls.2024.1378079; projection curation/sources/guardadofierros2024.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC11212217, 93598 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/guardadofierros2024.json.
  snapshot_sha256: 3b04f6d0c0d384d1718f33075e0eb48a3b9c77e7d9b97b2c39b7103f12d7e1c9
- evidence_id: src-gupta2022
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC9096145/
  locator: PMCID PMC9096145; DOI 10.1016/j.xpro.2022.101368; projection curation/sources/gupta2022.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC9096145, 199367 bytes, license
    CC-BY-NC-ND-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/gupta2022.json.
  snapshot_sha256: 5a19bc0ae92747586169326519711c7e21ecb3015e3d619215e15d5c3886b9b3
- evidence_id: src-hamada2023
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10403818/
  locator: PMCID PMC10403818; DOI 10.1186/s12866-023-02941-7; projection curation/sources/hamada2023.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC10403818, 140340 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/hamada2023.json.
  snapshot_sha256: 5567f3b31a1f18ca35a0a3b1ca2cd9b497a4e529083219c181b458d0af615893
- evidence_id: src-hamed2020
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7710787/
  locator: PMCID PMC7710787; DOI 10.1186/s43141-020-00096-w; projection curation/sources/hamed2020.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC7710787, 112903 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/hamed2020.json.
  snapshot_sha256: 8cd23101dd17fcf26fc2c4e6496f5c866cc94ceea222b3ba520a85912b9ba189
- evidence_id: src-jui2024
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC11293832/
  locator: PMCID PMC11293832; DOI 10.1099/acmi.0.000830.v4; projection curation/sources/jui2024.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC11293832, 131579 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/jui2024.json.
  snapshot_sha256: 976c75e54d734544fd32ca00987fed1e2e263904608a438e1256ec86527c8d38
- evidence_id: src-keytimu2026
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13110482/
  locator: PMCID PMC13110482; DOI 10.14202/vetworld.2026.920-932; projection curation/sources/keytimu2026.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC13110482, 126582 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/keytimu2026.json.
  snapshot_sha256: a825e285df97bca3882961cd68e11e89b5ada8a48e79bd51688b91f065f23935
- evidence_id: src-kostiuk2023
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10100763/
  locator: PMCID PMC10100763; DOI 10.1128/spectrum.04917-22; projection curation/sources/kostiuk2023.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC10100763, 169817 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/kostiuk2023.json.
  snapshot_sha256: 9944bc94dd909a0a7455f378ab1e209625eb477b420ab9751badecb1ac5a9d04
- evidence_id: src-krongdang2017
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5415181/
  locator: PMCID PMC5415181; DOI 10.1371/journal.pone.0176831; projection curation/sources/krongdang2017.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC5415181, 137541 bytes, license
    CC0-1.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/krongdang2017.json.
  snapshot_sha256: 934258d26ae4217da37430958fe0009c1103aa912ce44cb002f367c2a32b84ce
- evidence_id: src-kuznetsova2026
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13834732/
  locator: PMCID PMC13834732; DOI 10.1155/ijm/9764944; projection curation/sources/kuznetsova2026.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC13834732, 148235 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/kuznetsova2026.json.
  snapshot_sha256: f28567f2dc762a8b0d47fd2a4efe2631dc79d6b1669c09150ac98af04cb80bdd
- evidence_id: src-lai2025
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12054153/
  locator: PMCID PMC12054153; DOI 10.1128/spectrum.03257-24; projection curation/sources/lai2025.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC12054153, 149517 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/lai2025.json.
  snapshot_sha256: 4754099f7902ea0aa7567273d65d6f2343ec42dd3d6010149ef9a42b6fda12ca
- evidence_id: src-lallemand2016
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5175475/
  locator: PMCID PMC5175475; DOI 10.3389/fmicb.2016.02051; projection curation/sources/lallemand2016.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC5175475, 79023 bytes, license CC-BY-4.0)
    against cited xml:#<id> sections, tables, permissions, and projection curation/sources/lallemand2016.json.
  snapshot_sha256: 1fb2d13ca92a388e5a85aea3ce65d150d3067709aba072503e8219b5fb6a9486
- evidence_id: src-li2020
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7520987/
  locator: PMCID PMC7520987; DOI 10.1002/mbo3.1099; projection curation/sources/li2020.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC7520987, 78444 bytes, license CC-BY-4.0)
    against cited xml:#<id> sections, tables, permissions, and projection curation/sources/li2020.json.
  snapshot_sha256: 42ec84281ab09791db74dd59f25566d17f1acc534d9eeaa9fbd790a88864e567
- evidence_id: src-li2022
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC9821173/
  locator: PMCID PMC9821173; DOI 10.3390/ijms24010724; projection curation/sources/li2022.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC9821173, 234683 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/li2022.json.
  snapshot_sha256: df67130c2f7b5033dc71dfe0bd65a5c5682ae507d01e27debfeaa5d580c54553
- evidence_id: src-liu2023
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10714938/
  locator: PMCID PMC10714938; DOI 10.1128/spectrum.01804-23; projection curation/sources/liu2023.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC10714938, 140168 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/liu2023.json.
  snapshot_sha256: 7ed3032507d22e5ccee82c322f509b666f415c5b67c286996590e3f56eb769fc
- evidence_id: src-martini2013
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3688590/
  locator: PMCID PMC3688590; DOI 10.1371/journal.pone.0066580; projection curation/sources/martini2013.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC3688590, 95676 bytes, license CC-BY-4.0)
    against cited xml:#<id> sections, tables, permissions, and projection curation/sources/martini2013.json.
  snapshot_sha256: 59ef1881e6a5660519699d630a7e74376329779ae441eba97634ec6d374a5176
- evidence_id: src-matinmann2022
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC9228097/
  locator: PMCID PMC9228097; DOI 10.3390/pharmaceutics14061242; projection curation/sources/matinmann2022.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC9228097, 131279 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/matinmann2022.json.
  snapshot_sha256: d8ef72e337ad078000c8bf14bc7f988fc15556f54ed4321470b6ddaf512ef865
- evidence_id: src-mills2022
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC8939351/
  locator: PMCID PMC8939351; DOI 10.1128/aem.02302-21; projection curation/sources/mills2022.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC8939351, 163580 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/mills2022.json.
  snapshot_sha256: f3a47db087ec507ea4d231a2366b9a8ae0dcf0cc711df550283aae87c50a48a1
- evidence_id: src-mira2022
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC9562214/
  locator: PMCID PMC9562214; DOI 10.1371/journal.pone.0276040; projection curation/sources/mira2022.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC9562214, 95215 bytes, license CC-BY-4.0)
    against cited xml:#<id> sections, tables, permissions, and projection curation/sources/mira2022.json.
  snapshot_sha256: 43cf30c8ac469579a9c7a86263617e1b3e7fa31fc8c6d9c2e515ff17a49b34d8
- evidence_id: src-mogrovejo2020
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7147505/
  locator: PMCID PMC7147505; DOI 10.3389/fmicb.2020.00570; projection curation/sources/mogrovejo2020.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC7147505, 191345 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/mogrovejo2020.json.
  snapshot_sha256: e5e37a9382a08758dc417655693c8b02e99222328707c7046cb6988cb20fb017
- evidence_id: src-najar2022
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC9469766/
  locator: PMCID PMC9469766; DOI 10.3389/fmicb.2022.914037; projection curation/sources/najar2022.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC9469766, 167674 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/najar2022.json.
  snapshot_sha256: 20f5d71be365b5891ce705d30c71a8c8f2a8120c241edcb86a0f037fcb522824
- evidence_id: src-natriashvili2025
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12719787/
  locator: PMCID PMC12719787; DOI 10.1016/j.isci.2025.114123; projection curation/sources/natriashvili2025.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC12719787, 275763 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/natriashvili2025.json.
  snapshot_sha256: 062d69c0185c8d07a59ccaccaf661570d7936adf9e0f45f0e23e221c1567ffdc
- evidence_id: src-oluoch2025
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12417805/
  locator: PMCID PMC12417805; DOI 10.1002/mbo3.70058; projection curation/sources/oluoch2025.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC12417805, 133096 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/oluoch2025.json.
  snapshot_sha256: 208d9faf65e1b91baa737bb44fc650f5af0be12d8152bdf2b8581f85137797e0
- evidence_id: src-perez2017
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5483449/
  locator: PMCID PMC5483449; DOI 10.3389/fmicb.2017.01173; projection curation/sources/perez2017.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC5483449, 184717 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/perez2017.json.
  snapshot_sha256: 60dbba72f1818f55e511a5e75ee3207f870dd4dbb7b9a706c627b747b59a1093
- evidence_id: src-plakar2025
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC11714408/
  locator: PMCID PMC11714408; DOI 10.1016/j.heliyon.2024.e41126; projection curation/sources/plakar2025.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC11714408, 140881 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/plakar2025.json.
  snapshot_sha256: 9aae262f317f521d9cf622c9b04892a72d397e28bf0711995d32aa554fa0bfcf
- evidence_id: src-pozo2024
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10904179/
  locator: PMCID PMC10904179; DOI 10.1016/j.mex.2024.102622; projection curation/sources/pozo2024.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC10904179, 106067 bytes, license
    CC-BY-NC-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/pozo2024.json.
  snapshot_sha256: 1a880345326738e1926b506a9f776c986efc811f687ff836874149aac0ee382f
- evidence_id: src-rahman2025
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12700380/
  locator: PMCID PMC12700380; DOI 10.1371/journal.pone.0333844; projection curation/sources/rahman2025.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC12700380, 292116 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/rahman2025.json.
  snapshot_sha256: 2000b61b825841d4c5a8dc76b58104ca80d367230b5a87b273c4f76f6cd647f1
- evidence_id: src-segers2016
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4988216/
  locator: PMCID PMC4988216; DOI 10.1128/AEM.00510-16; projection curation/sources/segers2016.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC4988216, 111750 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/segers2016.json.
  snapshot_sha256: bd28464e9cbdc145075a340622c5253fb34dd30d8a21157919640e46a1efd38b
- evidence_id: src-slotved2017
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5540920/
  locator: PMCID PMC5540920; DOI 10.1038/s41598-017-07772-x; projection curation/sources/slotved2017.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC5540920, 77177 bytes, license CC-BY-4.0)
    against cited xml:#<id> sections, tables, permissions, and projection curation/sources/slotved2017.json.
  snapshot_sha256: 67f57782429ce7d71fdf62f85569f9214da1284f54115219bcda852ebc0695e0
- evidence_id: src-stiefel2015
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4337318/
  locator: PMCID PMC4337318; DOI 10.1186/s12866-015-0376-x; projection curation/sources/stiefel2015.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC4337318, 75431 bytes, license CC-BY-4.0)
    against cited xml:#<id> sections, tables, permissions, and projection curation/sources/stiefel2015.json.
  snapshot_sha256: 96924e51a81fe68e4957d85c6c6b60b00d83977facec473894f68123c7cfd4a3
- evidence_id: src-thirumala2022
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC9834081/
  locator: PMCID PMC9834081; DOI 10.3934/microbiol.2022031; projection curation/sources/thirumala2022.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC9834081, 66016 bytes, license CC-BY-4.0)
    against cited xml:#<id> sections, tables, permissions, and projection curation/sources/thirumala2022.json.
  snapshot_sha256: c380e5e8ac3a38607bcb0d4717c4347d509154f81e0261cd07d0811149239511
- evidence_id: src-tyc2016
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5199036/
  locator: PMCID PMC5199036; DOI 10.1371/journal.pone.0169090; projection curation/sources/tyc2016.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC5199036, 140170 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/tyc2016.json.
  snapshot_sha256: 45e04299ea1b4b326d14901435ff5e04888a603ae6312c23c5e4db8da0895108
- evidence_id: src-vaas2012
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3334903/
  locator: PMCID PMC3334903; DOI 10.1371/journal.pone.0034846; projection curation/sources/vaas2012.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC3334903, 180490 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/vaas2012.json.
  snapshot_sha256: acef6033b09ccd05b9f3503f0862657bed719c9f52594525abb6adb38918f388
- evidence_id: src-vinodhini2025
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12417121/
  locator: PMCID PMC12417121; DOI 10.3389/fmicb.2025.1643774; projection curation/sources/vinodhini2025.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC12417121, 128950 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/vinodhini2025.json.
  snapshot_sha256: 2264e9aa30a7b934084c13436b60628e33f3cb4e43239a20a4427be6a4cc5f38
- evidence_id: src-weitzel2021
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC8312684/
  locator: PMCID PMC8312684; DOI 10.3389/fmicb.2021.693066; projection curation/sources/weitzel2021.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC8312684, 153556 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/weitzel2021.json.
  snapshot_sha256: 00393b33004343da22b16f838e0b6acfe9dace900499cab55a0daab44f3b5561
- evidence_id: src-wu2025
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12654729/
  locator: PMCID PMC12654729; DOI 10.3390/microorganisms13112437; projection curation/sources/wu2025.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC12654729, 124279 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/wu2025.json.
  snapshot_sha256: c1f3b64674b748d99a506421ebe32a152ca0447fa189f2e64b601b5b8eb33b0d
- evidence_id: src-yangzom2019
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6771325/
  locator: PMCID PMC6771325; DOI 10.4103/JLP.JLP_5_19; projection curation/sources/yangzom2019.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Independently read raw PMC JATS XML (PMC6771325, 81247 bytes, license CC-BY-NC-SA-4.0)
    against cited xml:#<id> sections, tables, permissions, and projection curation/sources/yangzom2019.json.
  snapshot_sha256: 10ceef2187844d29028ac9d1782925663e5036c095feaecdd75fc260300acde5
- evidence_id: metpo-METPO-1000531
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1105
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000531
    (pH phenotype with numerical limits, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000532
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1106
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000532
    (salinity phenotype with numerical limits, entity_type=CLASS, property_type=None,
    role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000533
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1107
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000533
    (temperature phenotype with numerical limits, entity_type=CLASS, property_type=None,
    role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000601
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1111
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000601
    (oxygen preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000613
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1123
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000613
    (temperature preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000629
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1139
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000629
    (halophily preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000666
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1176
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000666
    (cell shape, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000697
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1207
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000697
    (gram stain, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000698
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1208
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000698
    (gram positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000699
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1209
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000699
    (gram negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000700
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1210
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000700
    (gram variable, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000701
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1211
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000701
    (motility, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000702
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1212
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000702
    (motile, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000703
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1213
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000703
    (non motile, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000870
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1290
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000870
    (sporulation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000871
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1291
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000871
    (spore forming, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000872
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1292
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000872
    (non-spore forming, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000881
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1293
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000881
    (cell length, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000882
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1294
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000882
    (cell width, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1003000
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1373
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1003000
    (pH growth preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1003021
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1383
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1003021
    (pigmentation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005010
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1400
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005010
    (indole test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005011
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1401
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005011
    (indole test positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005012
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1402
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005012
    (indole test negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005013
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1403
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005013
    (methyl red test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005014
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1404
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005014
    (methyl red test positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005015
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1405
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005015
    (methyl red test negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005016
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1406
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005016
    (Voges-Proskauer test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005017
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1407
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005017
    (Voges-Proskauer test positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005018
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1408
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005018
    (Voges-Proskauer test negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005025
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1410
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005025
    (hemolysis, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005026
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1411
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005026
    (hemolytic, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005027
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1412
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005027
    (non-hemolytic, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005039
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1421
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005039
    (nitrogen fixation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007005
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1423
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007005
    (flagellar arrangement, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007062
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1425
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007062
    (colony morphology, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007070
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1433
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007070
    (pressure tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007072
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1435
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007072
    (radiation tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007073
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1436
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007073
    (osmotic tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007074
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1437
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007074
    (metal tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007076
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1438
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007076
    (capsule presence, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007077
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1439
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007077
    (biofilm formation capability, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007080
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1440
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007080
    (catalase test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007081
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1441
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007081
    (oxidase test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007082
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1442
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007082
    (urease test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007083
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1443
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007083
    (catalase positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007084
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1444
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007084
    (catalase negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007085
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1445
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007085
    (oxidase positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007086
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1446
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007086
    (oxidase negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007087
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1447
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007087
    (urease positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007088
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1448
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007088
    (urease negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007089
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1449
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007089
    (coagulase activity, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007090
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1450
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007090
    (coagulase positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007091
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1451
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007091
    (coagulase negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007092
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1452
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007092
    (xerophilic phenotype, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000003
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1458
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000003
    (builds acid from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000004
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1459
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000004
    (builds base from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000005
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1460
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000005
    (builds gas from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000006
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1461
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000006
    (uses as carbon source, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000011
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1466
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000011
    (ferments, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000012
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1467
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000012
    (uses for growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000013
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1468
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000013
    (hydrolyzes, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000016
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1471
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000016
    (oxidizes, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000017
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1472
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000017
    (reduces, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000019
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1474
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000019
    (uses for respiration, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000064
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1513
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000064
    (tolerates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000065
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1514
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000065
    (does not tolerate, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000202
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1522
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000202
    (produces, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000210
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1530
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000210
    (accumulates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000302
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1561
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000302
    (shows activity of, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000517
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1579
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000517
    (grows in, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: native-gate-97c58ad
  kind: validation
  reference: just check
  locator: ruff + assaymech validate + assaymech.seed_audit + pytest -q
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: 'Full native gate passed at commit 97c58ad (exit 0): ruff passed, assaymech
    validate passed 87 records, seed_audit returned records=87, metpo_role_rows=71,
    sources=62, cmm_links=4, and pytest passed 298 tests (3 skipped).'
- evidence_id: vendored-and-template-gates
  kind: validation
  reference: just check-vendored; just check-template
  locator: scripts/.vendored_canon_ref; workflow/mech-template.json
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: All 22 governed artifacts matched the pinned claw revision (exit 0), and
    template/workflow profile checks returned status=current and Workflow profile
    valid (exit 0).
- evidence_id: site-build-check-97c58ad
  kind: validation
  reference: just build-site; just check-site
  locator: build/site/
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Static catalogue built cleanly from commit 97c58ad and passed check-site
    (87 records, 88 pages, valid bound hashes and local links).
- evidence_id: audit-mutation-proofs
  kind: validation
  reference: src/assaymech/seed_audit.py; tests/test_seed_evidence.py
  locator: run_remediation_mutation_proof.py + 21 in-memory adversarial mutations
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: 'All 21 adversarial in-memory mutations across symmetric seed_ids, operational
    controls, undeclared secondary studies, top-level cmm_targets, html:#/xlsx: regexes,
    and orphan catalogue entries were blocked; 6/6 fresh-process mutation proofs failed
    without their guards.'
- evidence_id: rights-and-immutability-audit
  kind: record_content
  reference: LICENSE-DATA; curation/source-catalogue.json; docs/seed-provenance.md
  locator: 62 sources; 29 immutable baseline files; 140 history sidecars
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: All 53 raw XML <permissions> blocks matched recorded SPDX licenses or unversioned
    CC-BY rights_note (48 CC-BY-4.0, 1 CC0-1.0, 1 CC-BY-NC-4.0, 1 CC-BY-NC-SA-4.0,
    1 CC-BY-NC-ND-4.0, 1 unversioned CC BY omitted), zero verbatim paywalled copying,
    all 62 projection_sha256 exact, all 140 append-only history sidecars valid, and
    all 29 original baseline files plus prior review bundle byte-exact unchanged.
- evidence_id: metpo-class-census
  kind: search
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes (all 291 non-deprecated classes)
  accessed_at: '2026-12-10T07:36:16Z'
  support: supports
  summary: Exhaustive scan of all 291 non-deprecated classes in pinned metpo.json
    confirmed zero additional missed ASSAY_IDENTITY classes and confirmed absence
    of active METPO classes for all 6 ungrounded operational assays (acid-fast ZN/Auramine
    O, BATH, bile solubility, SYTO 9/PI, ATP, phage plaque, inorganic Pi solubilization).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
  search_scope: Full local scan of all nodes in pinned metpo-pinned.json (commit 800c9d27913158efdf466edf2cd710dbf1ce893f)
    and all 87 tracked data/assays/*.yaml files; ignored .temp/ raw XMLs included
    for primary-source verification.
assessments:
- assessment_id: role-METPO-1000531
  area: grounding
  topic: pH phenotype with numerical limits (METPO:1000531) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000531
  evidence_ids:
  - metpo-METPO-1000531
  - metpo-class-census
- assessment_id: role-METPO-1000532
  area: grounding
  topic: salinity phenotype with numerical limits (METPO:1000532) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000532
  evidence_ids:
  - metpo-METPO-1000532
  - metpo-class-census
- assessment_id: role-METPO-1000533
  area: grounding
  topic: temperature phenotype with numerical limits (METPO:1000533) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000533
  evidence_ids:
  - metpo-METPO-1000533
  - metpo-class-census
- assessment_id: role-METPO-1000601
  area: grounding
  topic: oxygen preference (METPO:1000601) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000601
  evidence_ids:
  - metpo-METPO-1000601
  - metpo-class-census
- assessment_id: role-METPO-1000613
  area: grounding
  topic: temperature preference (METPO:1000613) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000613
  evidence_ids:
  - metpo-METPO-1000613
  - metpo-class-census
- assessment_id: role-METPO-1000629
  area: grounding
  topic: halophily preference (METPO:1000629) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000629
  evidence_ids:
  - metpo-METPO-1000629
  - metpo-class-census
- assessment_id: role-METPO-1000666
  area: grounding
  topic: cell shape (METPO:1000666) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000666
  evidence_ids:
  - metpo-METPO-1000666
  - metpo-class-census
- assessment_id: role-METPO-1000697
  area: grounding
  topic: gram stain (METPO:1000697) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000697
  evidence_ids:
  - metpo-METPO-1000697
  - metpo-class-census
- assessment_id: role-METPO-1000698
  area: grounding
  topic: gram positive (METPO:1000698) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1000698
  evidence_ids:
  - metpo-METPO-1000698
  - metpo-class-census
- assessment_id: role-METPO-1000699
  area: grounding
  topic: gram negative (METPO:1000699) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1000699
  evidence_ids:
  - metpo-METPO-1000699
  - metpo-class-census
- assessment_id: role-METPO-1000700
  area: grounding
  topic: gram variable (METPO:1000700) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1000700
  evidence_ids:
  - metpo-METPO-1000700
  - metpo-class-census
- assessment_id: role-METPO-1000701
  area: grounding
  topic: motility (METPO:1000701) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000701
  evidence_ids:
  - metpo-METPO-1000701
  - metpo-class-census
- assessment_id: role-METPO-1000702
  area: grounding
  topic: motile (METPO:1000702) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1000702
  evidence_ids:
  - metpo-METPO-1000702
  - metpo-class-census
- assessment_id: role-METPO-1000703
  area: grounding
  topic: non motile (METPO:1000703) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1000703
  evidence_ids:
  - metpo-METPO-1000703
  - metpo-class-census
- assessment_id: role-METPO-1000870
  area: grounding
  topic: sporulation (METPO:1000870) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000870
  evidence_ids:
  - metpo-METPO-1000870
  - metpo-class-census
- assessment_id: role-METPO-1000871
  area: grounding
  topic: spore forming (METPO:1000871) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1000871
  evidence_ids:
  - metpo-METPO-1000871
  - metpo-class-census
- assessment_id: role-METPO-1000872
  area: grounding
  topic: non-spore forming (METPO:1000872) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1000872
  evidence_ids:
  - metpo-METPO-1000872
  - metpo-class-census
- assessment_id: role-METPO-1000881
  area: grounding
  topic: cell length (METPO:1000881) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000881
  evidence_ids:
  - metpo-METPO-1000881
  - metpo-class-census
- assessment_id: role-METPO-1000882
  area: grounding
  topic: cell width (METPO:1000882) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000882
  evidence_ids:
  - metpo-METPO-1000882
  - metpo-class-census
- assessment_id: role-METPO-1003000
  area: grounding
  topic: pH growth preference (METPO:1003000) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1003000
  evidence_ids:
  - metpo-METPO-1003000
  - metpo-class-census
- assessment_id: role-METPO-1003021
  area: grounding
  topic: pigmentation (METPO:1003021) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1003021
  evidence_ids:
  - metpo-METPO-1003021
  - metpo-class-census
- assessment_id: role-METPO-1005010
  area: grounding
  topic: indole test (METPO:1005010) selection role
  outcome: supported
  summary: Verified named METPO assay class grounding both its ontology assay concept
    and its distinct sourced operational realization.
  target_ids:
  - selection:METPO:1005010
  evidence_ids:
  - metpo-METPO-1005010
  - metpo-class-census
- assessment_id: role-METPO-1005011
  area: grounding
  topic: indole test positive (METPO:1005011) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1005011
  evidence_ids:
  - metpo-METPO-1005011
  - metpo-class-census
- assessment_id: role-METPO-1005012
  area: grounding
  topic: indole test negative (METPO:1005012) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1005012
  evidence_ids:
  - metpo-METPO-1005012
  - metpo-class-census
- assessment_id: role-METPO-1005013
  area: grounding
  topic: methyl red test (METPO:1005013) selection role
  outcome: supported
  summary: Verified named METPO assay class grounding both its ontology assay concept
    and its distinct sourced operational realization.
  target_ids:
  - selection:METPO:1005013
  evidence_ids:
  - metpo-METPO-1005013
  - metpo-class-census
- assessment_id: role-METPO-1005014
  area: grounding
  topic: methyl red test positive (METPO:1005014) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1005014
  evidence_ids:
  - metpo-METPO-1005014
  - metpo-class-census
- assessment_id: role-METPO-1005015
  area: grounding
  topic: methyl red test negative (METPO:1005015) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1005015
  evidence_ids:
  - metpo-METPO-1005015
  - metpo-class-census
- assessment_id: role-METPO-1005016
  area: grounding
  topic: Voges-Proskauer test (METPO:1005016) selection role
  outcome: supported
  summary: Verified named METPO assay class grounding both its ontology assay concept
    and its distinct sourced operational realization.
  target_ids:
  - selection:METPO:1005016
  evidence_ids:
  - metpo-METPO-1005016
  - metpo-class-census
- assessment_id: role-METPO-1005017
  area: grounding
  topic: Voges-Proskauer test positive (METPO:1005017) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1005017
  evidence_ids:
  - metpo-METPO-1005017
  - metpo-class-census
- assessment_id: role-METPO-1005018
  area: grounding
  topic: Voges-Proskauer test negative (METPO:1005018) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1005018
  evidence_ids:
  - metpo-METPO-1005018
  - metpo-class-census
- assessment_id: role-METPO-1005025
  area: grounding
  topic: hemolysis (METPO:1005025) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1005025
  evidence_ids:
  - metpo-METPO-1005025
  - metpo-class-census
- assessment_id: role-METPO-1005026
  area: grounding
  topic: hemolytic (METPO:1005026) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1005026
  evidence_ids:
  - metpo-METPO-1005026
  - metpo-class-census
- assessment_id: role-METPO-1005027
  area: grounding
  topic: non-hemolytic (METPO:1005027) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1005027
  evidence_ids:
  - metpo-METPO-1005027
  - metpo-class-census
- assessment_id: role-METPO-1005039
  area: grounding
  topic: nitrogen fixation (METPO:1005039) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement. Modeled under MEASURES_PHENOTYPE due to schema
    GroundingRelation enum (biological process class documented in docs/seed-provenance.md).
  target_ids:
  - selection:METPO:1005039
  evidence_ids:
  - metpo-METPO-1005039
  - metpo-class-census
- assessment_id: role-METPO-1007005
  area: grounding
  topic: flagellar arrangement (METPO:1007005) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007005
  evidence_ids:
  - metpo-METPO-1007005
  - metpo-class-census
- assessment_id: role-METPO-1007062
  area: grounding
  topic: colony morphology (METPO:1007062) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007062
  evidence_ids:
  - metpo-METPO-1007062
  - metpo-class-census
- assessment_id: role-METPO-1007070
  area: grounding
  topic: pressure tolerance (METPO:1007070) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007070
  evidence_ids:
  - metpo-METPO-1007070
  - metpo-class-census
- assessment_id: role-METPO-1007072
  area: grounding
  topic: radiation tolerance (METPO:1007072) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007072
  evidence_ids:
  - metpo-METPO-1007072
  - metpo-class-census
- assessment_id: role-METPO-1007073
  area: grounding
  topic: osmotic tolerance (METPO:1007073) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007073
  evidence_ids:
  - metpo-METPO-1007073
  - metpo-class-census
- assessment_id: role-METPO-1007074
  area: grounding
  topic: metal tolerance (METPO:1007074) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007074
  evidence_ids:
  - metpo-METPO-1007074
  - metpo-class-census
- assessment_id: role-METPO-1007076
  area: grounding
  topic: capsule presence (METPO:1007076) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007076
  evidence_ids:
  - metpo-METPO-1007076
  - metpo-class-census
- assessment_id: role-METPO-1007077
  area: grounding
  topic: biofilm formation capability (METPO:1007077) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007077
  evidence_ids:
  - metpo-METPO-1007077
  - metpo-class-census
- assessment_id: role-METPO-1007080
  area: grounding
  topic: catalase test (METPO:1007080) selection role
  outcome: supported
  summary: Verified named METPO assay class grounding both its ontology assay concept
    and its distinct sourced operational realization.
  target_ids:
  - selection:METPO:1007080
  evidence_ids:
  - metpo-METPO-1007080
  - metpo-class-census
- assessment_id: role-METPO-1007081
  area: grounding
  topic: oxidase test (METPO:1007081) selection role
  outcome: supported
  summary: Verified named METPO assay class grounding both its ontology assay concept
    and its distinct sourced operational realization.
  target_ids:
  - selection:METPO:1007081
  evidence_ids:
  - metpo-METPO-1007081
  - metpo-class-census
- assessment_id: role-METPO-1007082
  area: grounding
  topic: urease test (METPO:1007082) selection role
  outcome: supported
  summary: Verified named METPO assay class grounding both its ontology assay concept
    and its distinct sourced operational realization.
  target_ids:
  - selection:METPO:1007082
  evidence_ids:
  - metpo-METPO-1007082
  - metpo-class-census
- assessment_id: role-METPO-1007083
  area: grounding
  topic: catalase positive (METPO:1007083) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1007083
  evidence_ids:
  - metpo-METPO-1007083
  - metpo-class-census
- assessment_id: role-METPO-1007084
  area: grounding
  topic: catalase negative (METPO:1007084) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1007084
  evidence_ids:
  - metpo-METPO-1007084
  - metpo-class-census
- assessment_id: role-METPO-1007085
  area: grounding
  topic: oxidase positive (METPO:1007085) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1007085
  evidence_ids:
  - metpo-METPO-1007085
  - metpo-class-census
- assessment_id: role-METPO-1007086
  area: grounding
  topic: oxidase negative (METPO:1007086) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1007086
  evidence_ids:
  - metpo-METPO-1007086
  - metpo-class-census
- assessment_id: role-METPO-1007087
  area: grounding
  topic: urease positive (METPO:1007087) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1007087
  evidence_ids:
  - metpo-METPO-1007087
  - metpo-class-census
- assessment_id: role-METPO-1007088
  area: grounding
  topic: urease negative (METPO:1007088) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1007088
  evidence_ids:
  - metpo-METPO-1007088
  - metpo-class-census
- assessment_id: role-METPO-1007089
  area: grounding
  topic: coagulase activity (METPO:1007089) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007089
  evidence_ids:
  - metpo-METPO-1007089
  - metpo-class-census
- assessment_id: role-METPO-1007090
  area: grounding
  topic: coagulase positive (METPO:1007090) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1007090
  evidence_ids:
  - metpo-METPO-1007090
  - metpo-class-census
- assessment_id: role-METPO-1007091
  area: grounding
  topic: coagulase negative (METPO:1007091) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1007091
  evidence_ids:
  - metpo-METPO-1007091
  - metpo-class-census
- assessment_id: role-METPO-1007092
  area: grounding
  topic: xerophilic phenotype (METPO:1007092) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007092
  evidence_ids:
  - metpo-METPO-1007092
  - metpo-class-census
- assessment_id: role-METPO-2000003
  area: grounding
  topic: builds acid from (METPO:2000003) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000003
  evidence_ids:
  - metpo-METPO-2000003
  - metpo-class-census
- assessment_id: role-METPO-2000004
  area: grounding
  topic: builds base from (METPO:2000004) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000004
  evidence_ids:
  - metpo-METPO-2000004
  - metpo-class-census
- assessment_id: role-METPO-2000005
  area: grounding
  topic: builds gas from (METPO:2000005) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000005
  evidence_ids:
  - metpo-METPO-2000005
  - metpo-class-census
- assessment_id: role-METPO-2000006
  area: grounding
  topic: uses as carbon source (METPO:2000006) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 3 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000006
  evidence_ids:
  - metpo-METPO-2000006
  - metpo-class-census
- assessment_id: role-METPO-2000011
  area: grounding
  topic: ferments (METPO:2000011) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 6 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000011
  evidence_ids:
  - metpo-METPO-2000011
  - metpo-class-census
- assessment_id: role-METPO-2000012
  area: grounding
  topic: uses for growth (METPO:2000012) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000012
  evidence_ids:
  - metpo-METPO-2000012
  - metpo-class-census
- assessment_id: role-METPO-2000013
  area: grounding
  topic: hydrolyzes (METPO:2000013) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 12 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000013
  evidence_ids:
  - metpo-METPO-2000013
  - metpo-class-census
- assessment_id: role-METPO-2000016
  area: grounding
  topic: oxidizes (METPO:2000016) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000016
  evidence_ids:
  - metpo-METPO-2000016
  - metpo-class-census
- assessment_id: role-METPO-2000017
  area: grounding
  topic: reduces (METPO:2000017) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000017
  evidence_ids:
  - metpo-METPO-2000017
  - metpo-class-census
- assessment_id: role-METPO-2000019
  area: grounding
  topic: uses for respiration (METPO:2000019) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000019
  evidence_ids:
  - metpo-METPO-2000019
  - metpo-class-census
- assessment_id: role-METPO-2000064
  area: grounding
  topic: tolerates (METPO:2000064) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 7 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000064
  evidence_ids:
  - metpo-METPO-2000064
  - metpo-class-census
- assessment_id: role-METPO-2000065
  area: grounding
  topic: does not tolerate (METPO:2000065) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 7 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000065
  evidence_ids:
  - metpo-METPO-2000065
  - metpo-class-census
- assessment_id: role-METPO-2000202
  area: grounding
  topic: produces (METPO:2000202) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 11 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000202
  evidence_ids:
  - metpo-METPO-2000202
  - metpo-class-census
- assessment_id: role-METPO-2000210
  area: grounding
  topic: accumulates (METPO:2000210) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000210
  evidence_ids:
  - metpo-METPO-2000210
  - metpo-class-census
- assessment_id: role-METPO-2000302
  area: grounding
  topic: shows activity of (METPO:2000302) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 12 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000302
  evidence_ids:
  - metpo-METPO-2000302
  - metpo-class-census
- assessment_id: role-METPO-2000517
  area: grounding
  topic: grows in (METPO:2000517) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 5 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000517
  evidence_ids:
  - metpo-METPO-2000517
  - metpo-class-census
- assessment_id: assay-acetylene-reduction-nitrogenase-assay
  area: evidence
  topic: Acetylene reduction gas-chromatography (ARA) nitrogenase activity assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec1, xml:#sec12, xml:#sec13,
    xml:#sec5, xml:#sec8) and pinned METPO (METPO:1005039 (MEASURES_PHENOTYPE), METPO:2000017
    (TESTS_PREDICATE)): operational method, measurement readout (unit ''umol N2 m^-2
    h^-1 (via C2H4 GC-FID)''), 1 sourced control block(s), explicit cmmmech gap, source
    license, and study limitations match primary source bytes with no invented parameters
    or organism-level result inflation.'
  target_ids:
  - AssayMech:acetylene-reduction-nitrogenase-assay
  evidence_ids:
  - src-fulweiler2015
  - metpo-METPO-1005039
  - metpo-METPO-2000017
- assessment_id: assay-agar-colony-morphology-pigmentation-assay
  area: evidence
  topic: Macroscopic agar colony morphology and pigmentation assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#mbo370058-sec-0060,
    xml:#mbo370058-sec-0080, xml:#mbo370058-sec-0290) and pinned METPO (METPO:1007062
    (MEASURES_PHENOTYPE), METPO:1003021 (MEASURES_PHENOTYPE)): operational method,
    measurement readout (unit omitted (qualitative or unresolved source unit)), explicit
    controls research gap, explicit cmmmech gap, source license, and study limitations
    match primary source bytes with no invented parameters or organism-level result
    inflation.'
  target_ids:
  - AssayMech:agar-colony-morphology-pigmentation-assay
  evidence_ids:
  - src-oluoch2025
  - metpo-METPO-1007062
  - metpo-METPO-1003021
- assessment_id: assay-antimicrobial-time-kill-kinetic-assay
  area: evidence
  topic: Antimicrobial time-kill kinetic bactericidal CFU assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#Sec1, xml:#Sec4, xml:#Sec6,
    xml:#Sec7, xml:#Sec8) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065
    (TESTS_PREDICATE)): operational method, measurement readout (unit ''CFU/mL (and
    h^-1)''), 1 sourced control block(s), explicit cmmmech gap, source license, and
    study limitations match primary source bytes with no invented parameters or organism-level
    result inflation.'
  target_ids:
  - AssayMech:antimicrobial-time-kill-kinetic-assay
  evidence_ids:
  - src-foerster2016
  - metpo-METPO-2000064
  - metpo-METPO-2000065
- assessment_id: assay-api-miniaturized-biochemical-panel-assay
  area: evidence
  topic: API miniaturized chromogenic and enzymatic strip profiling assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec008, xml:#sec014)
    and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000011 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:api-miniaturized-biochemical-panel-assay
  evidence_ids:
  - src-krongdang2017
  - metpo-METPO-2000302
  - metpo-METPO-2000011
- assessment_id: assay-atp-bioluminescence-viability-assay
  area: evidence
  topic: Luciferin-luciferase ATP bioluminescence (RLU) microbial detection assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#Sec1, xml:#Sec2, xml:#Sec6,
    xml:#Sec8, xml:#Sec9) and pinned METPO (explicit metpo research gap): operational
    method, measurement readout (unit ''RLU''), 1 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:atp-bioluminescence-viability-assay
  evidence_ids:
  - src-arroyo2017
  - metpo-class-census
- assessment_id: assay-auramine-o-fluorescence-acid-fast-stain
  area: evidence
  topic: Auramine O LED fluorescence acid-fast microscopy assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec1, xml:#sec2.1, xml:#sec2.3,
    xml:#sec5) and pinned METPO (explicit metpo research gap): operational method,
    measurement readout (unit omitted (qualitative or unresolved source unit)), 1
    sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes with no invented parameters or organism-level result
    inflation.'
  target_ids:
  - AssayMech:auramine-o-fluorescence-acid-fast-stain
  evidence_ids:
  - src-dzodanu2019
  - metpo-class-census
- assessment_id: assay-auxanographic-carbohydrate-assimilation-assay
  area: evidence
  topic: Auxanographic yeast-nitrogen-base (YNB) agar sole-carbohydrate assimilation
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec0010, xml:#sec0029)
    and pinned METPO (METPO:2000006 (TESTS_PREDICATE), METPO:2000012 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:auxanographic-carbohydrate-assimilation-assay
  evidence_ids:
  - src-bitew2023
  - metpo-METPO-2000006
  - metpo-METPO-2000012
- assessment_id: assay-bath-cell-surface-hydrophobicity-assay
  area: evidence
  topic: Bacterial adhesion to hydrocarbons (BATH) cell-surface hydrophobicity assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s3-9, xml:#s4-1) and
    pinned METPO (explicit metpo research gap): operational method, measurement readout
    (unit ''%''), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:bath-cell-surface-hydrophobicity-assay
  evidence_ids:
  - src-jui2024
  - metpo-class-census
- assessment_id: assay-bile-solubility-deoxycholate-assay
  area: evidence
  topic: Spectrophotometric sodium deoxycholate bile-solubility lysis assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#Sec1, xml:#Sec2, xml:#Sec4,
    xml:#Sec7, xml:#Sec9) and pinned METPO (explicit metpo research gap): operational
    method, measurement readout (unit ''OD units''), 1 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:bile-solubility-deoxycholate-assay
  evidence_ids:
  - src-slotved2017
  - metpo-class-census
- assessment_id: assay-biolog-phenotype-microarray-assay
  area: evidence
  topic: Biolog Phenotype MicroArray tetrazolium-redox respiration profiling assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s1, xml:#s2a, xml:#s2c,
    xml:#s2d, xml:#s3b, xml:#s3c, xml:#s4b) and pinned METPO (METPO:2000019 (TESTS_PREDICATE),
    METPO:2000006 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''OmniLog units''), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:biolog-phenotype-microarray-assay
  evidence_ids:
  - src-vaas2012
  - metpo-METPO-2000019
  - metpo-METPO-2000006
- assessment_id: assay-blood-agar-hemolysis-assay
  area: evidence
  topic: Blood agar hemolysis (alpha, beta, gamma) plate assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#S2.SS4, xml:#S3.SS2,
    xml:#S4.SS2, xml:#S4.SS4) and pinned METPO (METPO:1005025 (MEASURES_PHENOTYPE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:blood-agar-hemolysis-assay
  evidence_ids:
  - src-mogrovejo2020
  - metpo-METPO-1005025
- assessment_id: assay-broth-microdilution-mic-assay
  area: evidence
  topic: Broth microdilution minimum inhibitory concentration (MIC) and MBC assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s1, xml:#s2, xml:#s3-3,
    xml:#s4) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)):
    operational method, measurement readout (unit ''ug/mL''), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:broth-microdilution-mic-assay
  evidence_ids:
  - src-lallemand2016
  - src-mills2022
  - metpo-METPO-2000064
  - metpo-METPO-2000065
- assessment_id: assay-camp-synergistic-hemolysis-assay
  area: evidence
  topic: Christie-Atkins-Munch-Petersen (CAMP) synergistic hemolysis blood-agar assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s2-3, xml:#s3-1, xml:#s4)
    and pinned METPO (METPO:1005025 (MEASURES_PHENOTYPE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:camp-synergistic-hemolysis-assay
  evidence_ids:
  - src-lai2025
  - metpo-METPO-1005025
- assessment_id: assay-carbohydrate-fermentation-durham-assay
  area: evidence
  topic: Phenol red carbohydrate fermentation broth with Durham tube assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec0009, xml:#sec0029)
    and pinned METPO (METPO:2000011 (TESTS_PREDICATE), METPO:2000005 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:carbohydrate-fermentation-durham-assay
  evidence_ids:
  - src-bitew2023
  - metpo-METPO-2000011
  - metpo-METPO-2000005
- assessment_id: assay-catalase-h2o2-slide-assay
  area: evidence
  topic: 3% hydrogen peroxide slide catalase effervescence assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#mbo370058-sec-0130)
    and pinned METPO (METPO:1007080 (ASSAY_IDENTITY)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), explicit controls
    research gap, explicit cmmmech gap, source license, and study limitations match
    primary source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:catalase-h2o2-slide-assay
  evidence_ids:
  - src-oluoch2025
  - metpo-METPO-1007080
- assessment_id: assay-checkerboard-antimicrobial-interaction-assay
  area: evidence
  topic: Two-dimensional broth microdilution checkerboard antimicrobial interaction
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec0001, xml:#sec0012,
    xml:#sec0013, xml:#sec0014, xml:#sec0015, xml:#sec0016, xml:#sec0017, xml:#sec0018,
    xml:#sec0019, xml:#sec0020) and pinned METPO (METPO:2000064 (TESTS_PREDICATE),
    METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''% growth (and ug/mL MIC)''), 1 sourced control block(s), explicit cmmmech gap,
    source license, and study limitations match primary source bytes with no invented
    parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:checkerboard-antimicrobial-interaction-assay
  evidence_ids:
  - src-bellio2021
  - metpo-METPO-2000064
  - metpo-METPO-2000065
- assessment_id: assay-christensen-urea-agar-urease-assay
  area: evidence
  topic: Christensen urea agar phenol-red urease hydrolysis assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s2_1, xml:#s3_2, xml:#s4)
    and pinned METPO (METPO:1007082 (ASSAY_IDENTITY), METPO:2000013 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:christensen-urea-agar-urease-assay
  evidence_ids:
  - src-duranramirez2022
  - metpo-METPO-1007082
  - metpo-METPO-2000013
- assessment_id: assay-chrome-azurol-s-siderophore-assay
  area: evidence
  topic: Chrome Azurol S (CAS) blue-agar siderophore iron-chelation halo assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec-0004, xml:#sec-0009,
    xml:#sec2.4.4) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational
    method, measurement readout (unit ''ratio (mm/mm)''), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:chrome-azurol-s-siderophore-assay
  evidence_ids:
  - src-akindolire2025
  - src-kuznetsova2026
  - metpo-METPO-2000202
- assessment_id: assay-cmc-congo-red-cellulase-assay
  area: evidence
  topic: Carboxymethyl cellulose (CMC) Congo-red cellulase plate assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2.4.5, xml:#sec3.1)
    and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)):
    operational method, measurement readout (unit ''mm''), explicit controls research
    gap, explicit cmmmech gap, source license, and study limitations match primary
    source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:cmc-congo-red-cellulase-assay
  evidence_ids:
  - src-akindolire2025
  - metpo-METPO-2000013
  - metpo-METPO-2000302
- assessment_id: assay-crystal-violet-microtiter-biofilm-assay
  area: evidence
  topic: Crystal violet 96-well microtiter biofilm biomass assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec1, xml:#sec2.2, xml:#sec2.3,
    xml:#sec3.1, xml:#sec4) and pinned METPO (METPO:1007077 (MEASURES_PHENOTYPE)):
    operational method, measurement readout (unit ''A590''), explicit controls research
    gap, explicit cmmmech gap, source license, and study limitations match primary
    source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:crystal-violet-microtiter-biofilm-assay
  evidence_ids:
  - src-andersen2024
  - metpo-METPO-1007077
- assessment_id: assay-dnase-agar-hydrolysis-assay
  area: evidence
  topic: DNase agar hydrochloric-acid precipitation hydrolysis assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s2, xml:#s3, xml:#s4)
    and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:dnase-agar-hydrolysis-assay
  evidence_ids:
  - src-vinodhini2025
  - metpo-METPO-2000013
  - metpo-METPO-2000302
- assessment_id: assay-double-agar-overlay-phage-plaque-assay
  area: evidence
  topic: Double-agar overlay (DLA) bacteriophage plaque (PFU) enumeration assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#S2, xml:#S6) and pinned
    METPO (explicit metpo research gap): operational method, measurement readout (unit
    ''PFU/mL''), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:double-agar-overlay-phage-plaque-assay
  evidence_ids:
  - src-acs2020
  - metpo-class-census
- assessment_id: assay-drop-collapse-biosurfactant-assay
  area: evidence
  topic: 96-well oil-coated microplate drop-collapse biosurfactant assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s3-4, xml:#s3-6, xml:#s4-1)
    and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:drop-collapse-biosurfactant-assay
  evidence_ids:
  - src-jui2024
  - metpo-METPO-2000202
- assessment_id: assay-emulsification-index-e24-biosurfactant-assay
  area: evidence
  topic: 24-hour hydrocarbon emulsification index (E24) biosurfactant assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s3-4, xml:#s3-7, xml:#s3-8,
    xml:#s4-1, xml:#s4-6) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational
    method, measurement readout (unit ''%''), 1 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:emulsification-index-e24-biosurfactant-assay
  evidence_ids:
  - src-jui2024
  - metpo-METPO-2000202
- assessment_id: assay-esculin-hydrolysis-spot-assay
  area: evidence
  topic: Rapid sodium chloride-esculin-ferric-citrate hydrolysis spot assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2-6, xml:#sec2-8)
    and pinned METPO (METPO:2000013 (TESTS_PREDICATE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:esculin-hydrolysis-spot-assay
  evidence_ids:
  - src-yangzom2019
  - metpo-METPO-2000013
- assessment_id: assay-ethanol-stress-tolerance-assay
  area: evidence
  topic: Ethanol stress growth, fermentation gas, and CFU survival percentage assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec0012, xml:#sec0030)
    and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)):
    operational method, measurement readout (unit ''%''), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:ethanol-stress-tolerance-assay
  evidence_ids:
  - src-bitew2023
  - metpo-METPO-2000064
  - metpo-METPO-2000065
- assessment_id: assay-fluid-thioglycollate-aerobic-anaerobic-growth-assay
  area: evidence
  topic: Fluid thioglycollate and soybean-casein digest direct-inoculation sterility
    growth assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2dot9-pharmaceutics-14-01242,
    xml:#sec3dot3-pharmaceutics-14-01242) and pinned METPO (METPO:2000517 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay
  evidence_ids:
  - src-matinmann2022
  - metpo-METPO-2000517
- assessment_id: assay-gelatin-liquefaction-hydrolysis-assay
  area: evidence
  topic: Nutrient-gelatin liquefaction gelatinase hydrolysis tube assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#mbo370058-sec-0180)
    and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:gelatin-liquefaction-hydrolysis-assay
  evidence_ids:
  - src-oluoch2025
  - metpo-METPO-2000013
  - metpo-METPO-2000302
- assessment_id: assay-gram-stain-microscopy
  area: evidence
  topic: Standardized automated Gram stain microscopy assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#mbo31099-sec-0003, xml:#mbo31099-sec-0004,
    xml:#mbo31099-sec-0005, xml:#mbo31099-sec-0008, xml:#mbo31099-sec-0009, xml:#mbo31099-sec-0014)
    and pinned METPO (METPO:1000697 (MEASURES_PHENOTYPE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), explicit controls
    research gap, explicit cmmmech gap, source license, and study limitations match
    primary source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:gram-stain-microscopy
  evidence_ids:
  - src-li2020
  - metpo-METPO-1000697
- assessment_id: assay-heavy-metal-mic-tolerance-assay
  area: evidence
  topic: Heavy-metal broth-dilution minimum inhibitory concentration (MIC) tolerance
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s2, xml:#s3) and pinned
    METPO (METPO:1007074 (MEASURES_PHENOTYPE), METPO:2000064 (TESTS_PREDICATE), METPO:2000065
    (TESTS_PREDICATE)): operational method, measurement readout (unit ''mmol/L''),
    explicit controls research gap, explicit cmmmech gap, source license, and study
    limitations match primary source bytes with no invented parameters or organism-level
    result inflation.'
  target_ids:
  - AssayMech:heavy-metal-mic-tolerance-assay
  evidence_ids:
  - src-najar2022
  - metpo-METPO-1007074
  - metpo-METPO-2000064
  - metpo-METPO-2000065
- assessment_id: assay-hippurate-hydrolysis-ninhydrin-assay
  area: evidence
  topic: Sodium hippurate hydrolysis ninhydrin overlay assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2, xml:#sec3.2, xml:#sec6)
    and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:hippurate-hydrolysis-ninhydrin-assay
  evidence_ids:
  - src-gupta2022
  - metpo-METPO-2000013
  - metpo-METPO-2000302
- assessment_id: assay-hugh-leifson-of-assay
  area: evidence
  topic: Hugh-Leifson paired open and mineral-oil oxidation-fermentation (O-F) tube
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2.1) and pinned METPO
    (METPO:2000016 (TESTS_PREDICATE), METPO:2000011 (TESTS_PREDICATE), METPO:2000003
    (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative
    or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap,
    source license, and study limitations match primary source bytes with no invented
    parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:hugh-leifson-of-assay
  evidence_ids:
  - src-plakar2025
  - metpo-METPO-2000016
  - metpo-METPO-2000011
  - metpo-METPO-2000003
- assessment_id: assay-hydrostatic-pressure-growth-assay
  area: evidence
  topic: High hydrostatic pressure microbial cultivation and growth-yield assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s2a, xml:#s3a) and pinned
    METPO (METPO:1007070 (MEASURES_PHENOTYPE)): operational method, measurement readout
    (unit ''h^-1 (and OD600 at MPa)''), 1 sourced control block(s), explicit cmmmech
    gap, source license, and study limitations match primary source bytes with no
    invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:hydrostatic-pressure-growth-assay
  evidence_ids:
  - src-martini2013
  - metpo-METPO-1007070
- assessment_id: assay-hyperosmotic-glucose-tolerance-assay
  area: evidence
  topic: Hyperosmotic high-glucose broth dry-mass growth tolerance assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec0011, xml:#sec0030)
    and pinned METPO (METPO:1007073 (MEASURES_PHENOTYPE)): operational method, measurement
    readout (unit ''mg''), explicit controls research gap, explicit cmmmech gap, source
    license, and study limitations match primary source bytes with no invented parameters
    or organism-level result inflation.'
  target_ids:
  - AssayMech:hyperosmotic-glucose-tolerance-assay
  evidence_ids:
  - src-bitew2023
  - metpo-METPO-1007073
- assessment_id: assay-india-ink-capsule-stain
  area: evidence
  topic: India ink negative capsule staining microscopy assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s2-4, xml:#s3-3) and
    pinned METPO (METPO:1007076 (MEASURES_PHENOTYPE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:india-ink-capsule-stain
  evidence_ids:
  - src-liu2023
  - metpo-METPO-1007076
- assessment_id: assay-inorganic-phosphate-solubilization-assay
  area: evidence
  topic: Pikovskaya hydroxyapatite molybdenum-blue inorganic phosphate solubilization
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#S2.SS1, xml:#S2.SS6,
    xml:#S3.SS2, xml:#S4) and pinned METPO (explicit metpo research gap): operational
    method, measurement readout (unit ''mmol/L''), 1 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:inorganic-phosphate-solubilization-assay
  evidence_ids:
  - src-brito2020
  - metpo-class-census
- assessment_id: assay-kirby-bauer-disk-diffusion-assay
  area: evidence
  topic: Antimicrobial disk diffusion susceptibility assay (Kirby-Bauer / CLSI) scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s2-2, xml:#s2-3, xml:#s3-1,
    xml:#s3-2) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)):
    operational method, measurement readout (unit ''mm''), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:kirby-bauer-disk-diffusion-assay
  evidence_ids:
  - src-mills2022
  - metpo-METPO-2000064
  - metpo-METPO-2000065
- assessment_id: assay-koh-string-gram-type-assay
  area: evidence
  topic: 3% potassium hydroxide (KOH) string Gram-type assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#mbo370058-sec-0110,
    xml:#mbo370058-sec-0300) and pinned METPO (METPO:1000697 (MEASURES_PHENOTYPE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:koh-string-gram-type-assay
  evidence_ids:
  - src-oluoch2025
  - metpo-METPO-1000697
- assessment_id: assay-kovacs-reagent-indole-assay
  area: evidence
  topic: Kovacs reagent spectrophotometric supernatant indole assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2.3, xml:#sec3.1,
    xml:#sec9.1, xml:#sec9.3.5) and pinned METPO (METPO:1005010 (ASSAY_IDENTITY),
    METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''mmol/L''), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:kovacs-reagent-indole-assay
  evidence_ids:
  - src-natriashvili2025
  - metpo-METPO-1005010
  - metpo-METPO-2000202
- assessment_id: assay-lead-acetate-h2s-production-assay
  area: evidence
  topic: Lead-acetate paper strip hydrogen sulfide (H2S) production assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2dot2-microorganisms-13-02437,
    xml:#sec3dot1-microorganisms-13-02437) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:lead-acetate-h2s-production-assay
  evidence_ids:
  - src-wu2025
  - metpo-METPO-2000202
- assessment_id: assay-live-dead-syto9-pi-membrane-integrity-assay
  area: evidence
  topic: SYTO 9 and propidium iodide dual-fluorescence membrane-integrity assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#Sec1, xml:#Sec10, xml:#Sec11,
    xml:#Sec12, xml:#Sec19, xml:#Sec3, xml:#Sec4, xml:#Sec5, xml:#Sec6) and pinned
    METPO (explicit metpo research gap): operational method, measurement readout (unit
    ''RFU''), 1 sourced control block(s), explicit cmmmech gap, source license, and
    study limitations match primary source bytes with no invented parameters or organism-level
    result inflation.'
  target_ids:
  - AssayMech:live-dead-syto9-pi-membrane-integrity-assay
  evidence_ids:
  - src-stiefel2015
  - metpo-class-census
- assessment_id: assay-macconkey-lactose-differential-agar-assay
  area: evidence
  topic: MacConkey agar selective-differential lactose fermentation plate assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#Sec5, xml:#sec2-4, xml:#sec2-7)
    and pinned METPO (METPO:2000011 (TESTS_PREDICATE), METPO:2000517 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:macconkey-lactose-differential-agar-assay
  evidence_ids:
  - src-keytimu2026
  - src-hamed2020
  - metpo-METPO-2000011
  - metpo-METPO-2000517
- assessment_id: assay-mannitol-salt-agar-assay
  area: evidence
  topic: Mannitol Salt Agar (MSA) selective-differential halotolerance and mannitol
    fermentation assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s2, xml:#s3, xml:#s4)
    and pinned METPO (METPO:2000011 (TESTS_PREDICATE), METPO:2000003 (TESTS_PREDICATE),
    METPO:1000629 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit
    omitted (qualitative or unresolved source unit)), explicit controls research gap,
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:mannitol-salt-agar-assay
  evidence_ids:
  - src-vinodhini2025
  - metpo-METPO-2000011
  - metpo-METPO-2000003
  - metpo-METPO-1000629
- assessment_id: assay-methyl-red-broth-assay
  area: evidence
  topic: MR-VP broth methyl red mixed-acid fermentation assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#emi470252-sec-0016,
    xml:#emi470252-sec-0022) and pinned METPO (METPO:1005013 (ASSAY_IDENTITY), METPO:2000003
    (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative
    or unresolved source unit)), explicit controls research gap, explicit cmmmech
    gap, source license, and study limitations match primary source bytes with no
    invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:methyl-red-broth-assay
  evidence_ids:
  - src-chakma2025
  - metpo-METPO-1005013
  - metpo-METPO-2000003
- assessment_id: assay-moeller-ornithine-decarboxylase-assay
  area: evidence
  topic: Moeller mineral-oil-overlaid ornithine decarboxylase microplate assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2dot1-ijms-24-00724,
    xml:#sec2dot2-ijms-24-00724, xml:#sec3dot3-ijms-24-00724) and pinned METPO (METPO:2000302
    (TESTS_PREDICATE), METPO:2000004 (TESTS_PREDICATE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:moeller-ornithine-decarboxylase-assay
  evidence_ids:
  - src-li2022
  - metpo-METPO-2000302
  - metpo-METPO-2000004
- assessment_id: assay-most-probable-number-microplate-assay
  area: evidence
  topic: Miniaturized 96-well Most Probable Number (MPN) liquid-dilution enumeration
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2-10, xml:#sec2-5,
    xml:#sec2-6, xml:#sec2-8, xml:#sec3-1, xml:#sec3-4) and pinned METPO (METPO:2000517
    (TESTS_PREDICATE)): operational method, measurement readout (unit ''MPN/300 mL
    (or MPN/100 mL)''), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:most-probable-number-microplate-assay
  evidence_ids:
  - src-banting2016
  - metpo-METPO-2000517
- assessment_id: assay-nacl-salinity-growth-tolerance-assay
  area: evidence
  topic: Graded NaCl salinity growth tolerance assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2dot2-microorganisms-13-02437,
    xml:#sec3dot1-microorganisms-13-02437) and pinned METPO (METPO:1000629 (MEASURES_PHENOTYPE),
    METPO:1000532 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit
    ''% (w/v) NaCl (and OD600)''), explicit controls research gap, explicit cmmmech
    gap, source license, and study limitations match primary source bytes with no
    invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:nacl-salinity-growth-tolerance-assay
  evidence_ids:
  - src-wu2025
  - metpo-METPO-1000629
  - metpo-METPO-1000532
- assessment_id: assay-negative-stain-tem-flagellar-morphology
  area: evidence
  topic: Negative-stain transmission electron microscopy (TEM) flagellar and cellular
    morphology assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s2-4, xml:#s3-2) and
    pinned METPO (METPO:1007005 (MEASURES_PHENOTYPE), METPO:1000666 (MEASURES_PHENOTYPE)):
    operational method, measurement readout (unit ''um''), explicit controls research
    gap, explicit cmmmech gap, source license, and study limitations match primary
    source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:negative-stain-tem-flagellar-morphology
  evidence_ids:
  - src-barham2026
  - metpo-METPO-1007005
  - metpo-METPO-1000666
- assessment_id: assay-nessler-ammonia-production-assay
  area: evidence
  topic: Peptone-water Nessler's reagent ammonia production assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#Sec1312, xml:#Sec5)
    and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), explicit controls
    research gap, explicit cmmmech gap, source license, and study limitations match
    primary source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:nessler-ammonia-production-assay
  evidence_ids:
  - src-hamada2023
  - metpo-METPO-2000202
- assessment_id: assay-nitrate-reduction-broth-assay
  area: evidence
  topic: Nitrate broth sulfanilic-acid/naphthylamine and zinc-dust reduction assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s2.3.5, xml:#s3.3) and
    pinned METPO (METPO:2000017 (TESTS_PREDICATE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:nitrate-reduction-broth-assay
  evidence_ids:
  - src-thirumala2022
  - metpo-METPO-2000017
- assessment_id: assay-oil-spreading-biosurfactant-assay
  area: evidence
  topic: Oil-spreading Petri-dish interfacial clearance biosurfactant assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s3-4, xml:#s3-5, xml:#s4-1)
    and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:oil-spreading-biosurfactant-assay
  evidence_ids:
  - src-jui2024
  - metpo-METPO-2000202
- assessment_id: assay-onpg-beta-galactosidase-assay
  area: evidence
  topic: o-Nitrophenyl-beta-D-galactopyranoside (ONPG) colorimetric beta-galactosidase
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#Sec10, xml:#Sec14, xml:#Sec16,
    xml:#Sec23, xml:#Sec25, xml:#Sec27) and pinned METPO (METPO:2000302 (TESTS_PREDICATE),
    METPO:2000013 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''U/mL''), 1 sourced control block(s), explicit cmmmech gap, source license, and
    study limitations match primary source bytes with no invented parameters or organism-level
    result inflation.'
  target_ids:
  - AssayMech:onpg-beta-galactosidase-assay
  evidence_ids:
  - src-hamed2020
  - metpo-METPO-2000302
  - metpo-METPO-2000013
- assessment_id: assay-optical-density-od600-growth-assay
  area: evidence
  topic: Calibrated microplate optical density (OD600) microbial growth assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec001, xml:#sec004,
    xml:#sec005, xml:#sec007, xml:#sec008, xml:#sec009) and pinned METPO (METPO:2000517
    (TESTS_PREDICATE)): operational method, measurement readout (unit ''OD600 (calibrated
    to cells/mL and min^-1)''), 1 sourced control block(s), explicit cmmmech gap,
    source license, and study limitations match primary source bytes with no invented
    parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:optical-density-od600-growth-assay
  evidence_ids:
  - src-mira2022
  - metpo-METPO-2000517
- assessment_id: assay-oxidase-tmpd-filter-paper-assay
  area: evidence
  topic: Tetramethyl-p-phenylenediamine (TMPD) filter-paper cytochrome c oxidase assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s3-2) and pinned METPO
    (METPO:1007081 (ASSAY_IDENTITY)): operational method, measurement readout (unit
    omitted (qualitative or unresolved source unit)), explicit controls research gap,
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:oxidase-tmpd-filter-paper-assay
  evidence_ids:
  - src-jui2024
  - metpo-METPO-1007081
- assessment_id: assay-pectinase-iodine-plate-assay
  area: evidence
  topic: Citrus-pectin agar Lugol's iodine halo pectinase plate assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#mbo370058-sec-0040,
    xml:#mbo370058-sec-0260) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302
    (TESTS_PREDICATE)): operational method, measurement readout (unit ''ratio (mm/mm)''),
    explicit controls research gap, explicit cmmmech gap, source license, and study
    limitations match primary source bytes with no invented parameters or organism-level
    result inflation.'
  target_ids:
  - AssayMech:pectinase-iodine-plate-assay
  evidence_ids:
  - src-oluoch2025
  - metpo-METPO-2000013
  - metpo-METPO-2000302
- assessment_id: assay-ph-growth-range-assay
  area: evidence
  topic: pH-gradient microbial growth range assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2dot2-microorganisms-13-02437,
    xml:#sec3dot1-microorganisms-13-02437) and pinned METPO (METPO:1003000 (MEASURES_PHENOTYPE),
    METPO:1000531 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit
    ''pH units (and OD600)''), explicit controls research gap, explicit cmmmech gap,
    source license, and study limitations match primary source bytes with no invented
    parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:ph-growth-range-assay
  evidence_ids:
  - src-wu2025
  - metpo-METPO-1003000
  - metpo-METPO-1000531
- assessment_id: assay-picric-acid-hcn-production-assay
  area: evidence
  topic: Glycine-supplemented agar alkaline picric-acid filter-paper HCN production
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#Sec1314, xml:#Sec6)
    and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), explicit controls
    research gap, explicit cmmmech gap, source license, and study limitations match
    primary source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:picric-acid-hcn-production-assay
  evidence_ids:
  - src-hamada2023
  - metpo-METPO-2000202
- assessment_id: assay-polygalacturonase-dns-reducing-sugar-assay
  area: evidence
  topic: Polygalacturonic acid DNS reducing-sugar pectinase spectrophotometric assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#mbo370058-sec-0050,
    xml:#mbo370058-sec-0270) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302
    (TESTS_PREDICATE)): operational method, measurement readout (unit ''U/mL''), 1
    sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes with no invented parameters or organism-level result
    inflation.'
  target_ids:
  - AssayMech:polygalacturonase-dns-reducing-sugar-assay
  evidence_ids:
  - src-oluoch2025
  - metpo-METPO-2000013
  - metpo-METPO-2000302
- assessment_id: assay-resazurin-microplate-viability-assay
  area: evidence
  topic: Resazurin (AlamarBlue) fluorometric metabolic viability microplate assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec007, xml:#sec008,
    xml:#sec010, xml:#sec016) and pinned METPO (METPO:2000017 (TESTS_PREDICATE), METPO:2000064
    (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement
    readout (unit ''RFU''), 1 sourced control block(s), explicit cmmmech gap, source
    license, and study limitations match primary source bytes with no invented parameters
    or organism-level result inflation.'
  target_ids:
  - AssayMech:resazurin-microplate-viability-assay
  evidence_ids:
  - src-tyc2016
  - metpo-METPO-2000017
  - metpo-METPO-2000064
  - metpo-METPO-2000065
- assessment_id: assay-salkowski-colorimetric-iaa-assay
  area: evidence
  topic: Salkowski colorimetric indole-3-acetic acid (IAA) screening assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s2_2, xml:#s2_2_1, xml:#s3_1,
    xml:#s4, xml:#s5) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational
    method, measurement readout (unit ''mg/L''), 1 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:salkowski-colorimetric-iaa-assay
  evidence_ids:
  - src-guardadofierros2024
  - metpo-METPO-2000202
- assessment_id: assay-schaeffer-fulton-endospore-stain
  area: evidence
  topic: Schaeffer-Fulton malachite-green endospore staining microscopy assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2dot2-polymers-13-01870,
    xml:#sec3dot2-polymers-13-01870) and pinned METPO (METPO:1000870 (MEASURES_PHENOTYPE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:schaeffer-fulton-endospore-stain
  evidence_ids:
  - src-aragosa2021
  - metpo-METPO-1000870
- assessment_id: assay-sem-cell-and-colony-morphometry
  area: evidence
  topic: Scanning electron microscopy (SEM) cellular morphometry assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec004, xml:#sec018)
    and pinned METPO (METPO:1000666 (MEASURES_PHENOTYPE), METPO:1000881 (MEASURES_PHENOTYPE),
    METPO:1000882 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit
    ''um''), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:sem-cell-and-colony-morphometry
  evidence_ids:
  - src-rahman2025
  - metpo-METPO-1000666
  - metpo-METPO-1000881
  - metpo-METPO-1000882
- assessment_id: assay-semisolid-agar-oxygen-requirement-assay
  area: evidence
  topic: Semisolid agar stab oxygen-requirement classification assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#mbo370058-sec-0100)
    and pinned METPO (METPO:1000601 (MEASURES_PHENOTYPE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), explicit controls
    research gap, explicit cmmmech gap, source license, and study limitations match
    primary source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:semisolid-agar-oxygen-requirement-assay
  evidence_ids:
  - src-oluoch2025
  - metpo-METPO-1000601
- assessment_id: assay-sim-semisolid-agar-motility-assay
  area: evidence
  topic: SIM semisolid agar stab bacterial motility assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2.4.8, xml:#sec3.3)
    and pinned METPO (METPO:1000701 (MEASURES_PHENOTYPE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), explicit controls
    research gap, explicit cmmmech gap, source license, and study limitations match
    primary source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:sim-semisolid-agar-motility-assay
  evidence_ids:
  - src-akindolire2025
  - metpo-METPO-1000701
- assessment_id: assay-simmons-citrate-utilization-assay
  area: evidence
  topic: Simmons citrate agar sole-carbon-source utilization assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s2-2, xml:#s3-2, xml:#s4-1)
    and pinned METPO (METPO:2000006 (TESTS_PREDICATE), METPO:2000004 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:simmons-citrate-utilization-assay
  evidence_ids:
  - src-kostiuk2023
  - src-jui2024
  - metpo-METPO-2000006
  - metpo-METPO-2000004
- assessment_id: assay-skim-milk-casein-hydrolysis-assay
  area: evidence
  topic: Skim-milk agar extracellular caseinase/protease hydrolysis plate assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2.4.6, xml:#sec3.1)
    and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)):
    operational method, measurement readout (unit ''mm''), explicit controls research
    gap, explicit cmmmech gap, source license, and study limitations match primary
    source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:skim-milk-casein-hydrolysis-assay
  evidence_ids:
  - src-akindolire2025
  - metpo-METPO-2000013
  - metpo-METPO-2000302
- assessment_id: assay-soft-agar-swarming-motility-assay
  area: evidence
  topic: Soft-agar radial swarming motility plate assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec0009, xml:#sec0010,
    xml:#sec0012, xml:#sec0013) and pinned METPO (METPO:1000701 (MEASURES_PHENOTYPE)):
    operational method, measurement readout (unit ''mm''), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:soft-agar-swarming-motility-assay
  evidence_ids:
  - src-pozo2024
  - metpo-METPO-1000701
- assessment_id: assay-starch-hydrolysis-iodine-assay
  area: evidence
  topic: Starch agar Lugol's/Gram's iodine amylase hydrolysis assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#S2.SS1, xml:#S2.SS4)
    and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:starch-hydrolysis-iodine-assay
  evidence_ids:
  - src-dai2020
  - metpo-METPO-2000013
  - metpo-METPO-2000302
- assessment_id: assay-sudan-black-b-phb-granule-stain
  area: evidence
  topic: Sudan Black B intracellular PHB granule staining assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2dot3dot2-polymers-13-01870)
    and pinned METPO (METPO:2000210 (TESTS_PREDICATE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), explicit controls
    research gap, explicit cmmmech gap, source license, and study limitations match
    primary source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:sudan-black-b-phb-granule-stain
  evidence_ids:
  - src-aragosa2021
  - metpo-METPO-2000210
- assessment_id: assay-temperature-growth-range-assay
  area: evidence
  topic: Multi-temperature microbial growth range assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2dot2-microorganisms-13-02437,
    xml:#sec3dot1-microorganisms-13-02437) and pinned METPO (METPO:1000613 (MEASURES_PHENOTYPE),
    METPO:1000533 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit
    ''degC (and OD600)''), explicit controls research gap, explicit cmmmech gap, source
    license, and study limitations match primary source bytes with no invented parameters
    or organism-level result inflation.'
  target_ids:
  - AssayMech:temperature-growth-range-assay
  evidence_ids:
  - src-wu2025
  - metpo-METPO-1000613
  - metpo-METPO-1000533
- assessment_id: assay-tributyrin-lipase-hydrolysis-assay
  area: evidence
  topic: Modified tributyrin agar lipolytic/esterase clearance plate assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec0015, xml:#sec0020,
    xml:#sec0025) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302
    (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative
    or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap,
    source license, and study limitations match primary source bytes with no invented
    parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:tributyrin-lipase-hydrolysis-assay
  evidence_ids:
  - src-carrazcopalafox2018
  - metpo-METPO-2000013
  - metpo-METPO-2000302
- assessment_id: assay-triple-sugar-iron-agar-assay
  area: evidence
  topic: Triple Sugar Iron (TSI) agar slant-and-butt fermentation, gas, and H2S assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#emi470252-sec-0017,
    xml:#emi470252-sec-0022) and pinned METPO (METPO:2000011 (TESTS_PREDICATE), METPO:2000003
    (TESTS_PREDICATE), METPO:2000005 (TESTS_PREDICATE), METPO:2000202 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes with no invented parameters or
    organism-level result inflation.'
  target_ids:
  - AssayMech:triple-sugar-iron-agar-assay
  evidence_ids:
  - src-chakma2025
  - metpo-METPO-2000011
  - metpo-METPO-2000003
  - metpo-METPO-2000005
  - metpo-METPO-2000202
- assessment_id: assay-tube-coagulase-plasma-assay
  area: evidence
  topic: Tube coagulase rabbit-plasma clotting assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s2, xml:#s3, xml:#s4)
    and pinned METPO (METPO:1007089 (MEASURES_PHENOTYPE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), explicit controls
    research gap, explicit cmmmech gap, source license, and study limitations match
    primary source bytes with no invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:tube-coagulase-plasma-assay
  evidence_ids:
  - src-vinodhini2025
  - metpo-METPO-1007089
- assessment_id: assay-uv-radiation-cfu-survival-assay
  area: evidence
  topic: Artificial UVB (313 nm) dose-response microbial CFU survival assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s1) and pinned METPO
    (METPO:1007072 (MEASURES_PHENOTYPE)): operational method, measurement readout
    (unit ''% CFU survival (at kJ/m^2)''), 1 sourced control block(s), explicit cmmmech
    gap, source license, and study limitations match primary source bytes with no
    invented parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:uv-radiation-cfu-survival-assay
  evidence_ids:
  - src-perez2017
  - metpo-METPO-1007072
- assessment_id: assay-viable-plate-count-cfu-assay
  area: evidence
  topic: Serial-dilution agar plate count (CFU) culturable enumeration assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#S1, xml:#S3, xml:#S4.SS2.SSS1,
    xml:#S4.SS2.SSS2.Px1, xml:#S4.SS2.SSS3) and pinned METPO (METPO:2000517 (TESTS_PREDICATE)):
    operational method, measurement readout (unit ''CFU/g (or CFU/mL)''), explicit
    controls research gap, explicit cmmmech gap, source license, and study limitations
    match primary source bytes with no invented parameters or organism-level result
    inflation.'
  target_ids:
  - AssayMech:viable-plate-count-cfu-assay
  evidence_ids:
  - src-weitzel2021
  - metpo-METPO-2000517
- assessment_id: assay-voges-proskauer-barritt-assay
  area: evidence
  topic: Barritt's reagent (alpha-naphthol and KOH) Voges-Proskauer acetoin assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#s3-2) and pinned METPO
    (METPO:1005016 (ASSAY_IDENTITY), METPO:2000202 (TESTS_PREDICATE)): operational
    method, measurement readout (unit omitted (qualitative or unresolved source unit)),
    explicit controls research gap, explicit cmmmech gap, source license, and study
    limitations match primary source bytes with no invented parameters or organism-level
    result inflation.'
  target_ids:
  - AssayMech:voges-proskauer-barritt-assay
  evidence_ids:
  - src-jui2024
  - metpo-METPO-1005016
  - metpo-METPO-2000202
- assessment_id: assay-water-activity-growth-tolerance-assay
  area: evidence
  topic: Controlled water-activity (aw) glycerol-amended agar radial growth tolerance
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec2-1, xml:#sec2-2,
    xml:#sec3-1, xml:#sec4) and pinned METPO (METPO:1007073 (MEASURES_PHENOTYPE),
    METPO:1007092 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit
    ''mm/day (at verified aw)''), 1 sourced control block(s), explicit cmmmech gap,
    source license, and study limitations match primary source bytes with no invented
    parameters or organism-level result inflation.'
  target_ids:
  - AssayMech:water-activity-growth-tolerance-assay
  evidence_ids:
  - src-segers2016
  - metpo-METPO-1007073
  - metpo-METPO-1007092
- assessment_id: assay-ziehl-neelsen-acid-fast-stain
  area: evidence
  topic: Ziehl-Neelsen hot carbol-fuchsin acid-fast microscopy assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently verified against raw JATS XML (xml:#sec1, xml:#sec2.1, xml:#sec2.2,
    xml:#sec5) and pinned METPO (explicit metpo research gap): operational method,
    measurement readout (unit omitted (qualitative or unresolved source unit)), 1
    sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes with no invented parameters or organism-level result
    inflation.'
  target_ids:
  - AssayMech:ziehl-neelsen-acid-fast-stain
  evidence_ids:
  - src-dzodanu2019
  - metpo-class-census
- assessment_id: provenance-and-rights-cohort
  area: provenance
  topic: Source catalogue digests, licenses, projections, and append-only history
  outcome: supported
  summary: All 62 source projections match exact catalogue SHA-256 digests with uniform
    'facts' keys and zero verbatim paywalled copying; all 53 raw XML <permissions>
    blocks match recorded SPDX licenses or rights_note; all 140 append-only history
    sidecars match inline events.
  target_ids:
  - AssayMech:acetylene-reduction-nitrogenase-assay
  - AssayMech:agar-colony-morphology-pigmentation-assay
  - AssayMech:antimicrobial-time-kill-kinetic-assay
  - AssayMech:api-miniaturized-biochemical-panel-assay
  - AssayMech:atp-bioluminescence-viability-assay
  - AssayMech:auramine-o-fluorescence-acid-fast-stain
  - AssayMech:auxanographic-carbohydrate-assimilation-assay
  - AssayMech:bath-cell-surface-hydrophobicity-assay
  - AssayMech:bile-solubility-deoxycholate-assay
  - AssayMech:biolog-phenotype-microarray-assay
  - AssayMech:blood-agar-hemolysis-assay
  - AssayMech:broth-microdilution-mic-assay
  - AssayMech:camp-synergistic-hemolysis-assay
  - AssayMech:carbohydrate-fermentation-durham-assay
  - AssayMech:catalase-h2o2-slide-assay
  - AssayMech:checkerboard-antimicrobial-interaction-assay
  - AssayMech:christensen-urea-agar-urease-assay
  - AssayMech:chrome-azurol-s-siderophore-assay
  - AssayMech:cmc-congo-red-cellulase-assay
  - AssayMech:crystal-violet-microtiter-biofilm-assay
  - AssayMech:dnase-agar-hydrolysis-assay
  - AssayMech:double-agar-overlay-phage-plaque-assay
  - AssayMech:drop-collapse-biosurfactant-assay
  - AssayMech:emulsification-index-e24-biosurfactant-assay
  - AssayMech:esculin-hydrolysis-spot-assay
  - AssayMech:ethanol-stress-tolerance-assay
  - AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay
  - AssayMech:gelatin-liquefaction-hydrolysis-assay
  - AssayMech:gram-stain-microscopy
  - AssayMech:heavy-metal-mic-tolerance-assay
  - AssayMech:hippurate-hydrolysis-ninhydrin-assay
  - AssayMech:hugh-leifson-of-assay
  - AssayMech:hydrostatic-pressure-growth-assay
  - AssayMech:hyperosmotic-glucose-tolerance-assay
  - AssayMech:india-ink-capsule-stain
  - AssayMech:inorganic-phosphate-solubilization-assay
  - AssayMech:kirby-bauer-disk-diffusion-assay
  - AssayMech:koh-string-gram-type-assay
  - AssayMech:kovacs-reagent-indole-assay
  - AssayMech:lead-acetate-h2s-production-assay
  - AssayMech:live-dead-syto9-pi-membrane-integrity-assay
  - AssayMech:macconkey-lactose-differential-agar-assay
  - AssayMech:mannitol-salt-agar-assay
  - AssayMech:methyl-red-broth-assay
  - AssayMech:moeller-ornithine-decarboxylase-assay
  - AssayMech:most-probable-number-microplate-assay
  - AssayMech:nacl-salinity-growth-tolerance-assay
  - AssayMech:negative-stain-tem-flagellar-morphology
  - AssayMech:nessler-ammonia-production-assay
  - AssayMech:nitrate-reduction-broth-assay
  - AssayMech:oil-spreading-biosurfactant-assay
  - AssayMech:onpg-beta-galactosidase-assay
  - AssayMech:optical-density-od600-growth-assay
  - AssayMech:oxidase-tmpd-filter-paper-assay
  - AssayMech:pectinase-iodine-plate-assay
  - AssayMech:ph-growth-range-assay
  - AssayMech:picric-acid-hcn-production-assay
  - AssayMech:polygalacturonase-dns-reducing-sugar-assay
  - AssayMech:resazurin-microplate-viability-assay
  - AssayMech:salkowski-colorimetric-iaa-assay
  - AssayMech:schaeffer-fulton-endospore-stain
  - AssayMech:sem-cell-and-colony-morphometry
  - AssayMech:semisolid-agar-oxygen-requirement-assay
  - AssayMech:sim-semisolid-agar-motility-assay
  - AssayMech:simmons-citrate-utilization-assay
  - AssayMech:skim-milk-casein-hydrolysis-assay
  - AssayMech:soft-agar-swarming-motility-assay
  - AssayMech:starch-hydrolysis-iodine-assay
  - AssayMech:sudan-black-b-phb-granule-stain
  - AssayMech:temperature-growth-range-assay
  - AssayMech:tributyrin-lipase-hydrolysis-assay
  - AssayMech:triple-sugar-iron-agar-assay
  - AssayMech:tube-coagulase-plasma-assay
  - AssayMech:uv-radiation-cfu-survival-assay
  - AssayMech:viable-plate-count-cfu-assay
  - AssayMech:voges-proskauer-barritt-assay
  - AssayMech:water-activity-growth-tolerance-assay
  - AssayMech:ziehl-neelsen-acid-fast-stain
  evidence_ids:
  - rights-and-immutability-audit
  - native-gate-97c58ad
- assessment_id: hardened-seed-audit-and-immutability
  area: consistency
  topic: Hardened offline seed_audit.py invariants and baseline/governed immutability
  outcome: supported
  summary: 'Adversarial review closed symmetric seed_ids, operational controls binding,
    declared secondary_references, top-level cmm_targets, html:#/xlsx: regex, and
    orphan-catalogue checks (21/21 in-memory mutations blocked; 6/6 fresh-process
    mutation proofs killed), while all 29 original baseline files, prior review bundle,
    and 22 governed artifacts remain untouched.'
  target_ids:
  - AssayMech:acetylene-reduction-nitrogenase-assay
  - AssayMech:agar-colony-morphology-pigmentation-assay
  - AssayMech:antimicrobial-time-kill-kinetic-assay
  - AssayMech:api-miniaturized-biochemical-panel-assay
  - AssayMech:atp-bioluminescence-viability-assay
  - AssayMech:auramine-o-fluorescence-acid-fast-stain
  - AssayMech:auxanographic-carbohydrate-assimilation-assay
  - AssayMech:bath-cell-surface-hydrophobicity-assay
  - AssayMech:bile-solubility-deoxycholate-assay
  - AssayMech:biolog-phenotype-microarray-assay
  - AssayMech:blood-agar-hemolysis-assay
  - AssayMech:broth-microdilution-mic-assay
  - AssayMech:camp-synergistic-hemolysis-assay
  - AssayMech:carbohydrate-fermentation-durham-assay
  - AssayMech:catalase-h2o2-slide-assay
  - AssayMech:checkerboard-antimicrobial-interaction-assay
  - AssayMech:christensen-urea-agar-urease-assay
  - AssayMech:chrome-azurol-s-siderophore-assay
  - AssayMech:cmc-congo-red-cellulase-assay
  - AssayMech:crystal-violet-microtiter-biofilm-assay
  - AssayMech:dnase-agar-hydrolysis-assay
  - AssayMech:double-agar-overlay-phage-plaque-assay
  - AssayMech:drop-collapse-biosurfactant-assay
  - AssayMech:emulsification-index-e24-biosurfactant-assay
  - AssayMech:esculin-hydrolysis-spot-assay
  - AssayMech:ethanol-stress-tolerance-assay
  - AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay
  - AssayMech:gelatin-liquefaction-hydrolysis-assay
  - AssayMech:gram-stain-microscopy
  - AssayMech:heavy-metal-mic-tolerance-assay
  - AssayMech:hippurate-hydrolysis-ninhydrin-assay
  - AssayMech:hugh-leifson-of-assay
  - AssayMech:hydrostatic-pressure-growth-assay
  - AssayMech:hyperosmotic-glucose-tolerance-assay
  - AssayMech:india-ink-capsule-stain
  - AssayMech:inorganic-phosphate-solubilization-assay
  - AssayMech:kirby-bauer-disk-diffusion-assay
  - AssayMech:koh-string-gram-type-assay
  - AssayMech:kovacs-reagent-indole-assay
  - AssayMech:lead-acetate-h2s-production-assay
  - AssayMech:live-dead-syto9-pi-membrane-integrity-assay
  - AssayMech:macconkey-lactose-differential-agar-assay
  - AssayMech:mannitol-salt-agar-assay
  - AssayMech:methyl-red-broth-assay
  - AssayMech:moeller-ornithine-decarboxylase-assay
  - AssayMech:most-probable-number-microplate-assay
  - AssayMech:nacl-salinity-growth-tolerance-assay
  - AssayMech:negative-stain-tem-flagellar-morphology
  - AssayMech:nessler-ammonia-production-assay
  - AssayMech:nitrate-reduction-broth-assay
  - AssayMech:oil-spreading-biosurfactant-assay
  - AssayMech:onpg-beta-galactosidase-assay
  - AssayMech:optical-density-od600-growth-assay
  - AssayMech:oxidase-tmpd-filter-paper-assay
  - AssayMech:pectinase-iodine-plate-assay
  - AssayMech:ph-growth-range-assay
  - AssayMech:picric-acid-hcn-production-assay
  - AssayMech:polygalacturonase-dns-reducing-sugar-assay
  - AssayMech:resazurin-microplate-viability-assay
  - AssayMech:salkowski-colorimetric-iaa-assay
  - AssayMech:schaeffer-fulton-endospore-stain
  - AssayMech:sem-cell-and-colony-morphometry
  - AssayMech:semisolid-agar-oxygen-requirement-assay
  - AssayMech:sim-semisolid-agar-motility-assay
  - AssayMech:simmons-citrate-utilization-assay
  - AssayMech:skim-milk-casein-hydrolysis-assay
  - AssayMech:soft-agar-swarming-motility-assay
  - AssayMech:starch-hydrolysis-iodine-assay
  - AssayMech:sudan-black-b-phb-granule-stain
  - AssayMech:temperature-growth-range-assay
  - AssayMech:tributyrin-lipase-hydrolysis-assay
  - AssayMech:triple-sugar-iron-agar-assay
  - AssayMech:tube-coagulase-plasma-assay
  - AssayMech:uv-radiation-cfu-survival-assay
  - AssayMech:viable-plate-count-cfu-assay
  - AssayMech:voges-proskauer-barritt-assay
  - AssayMech:water-activity-growth-tolerance-assay
  - AssayMech:ziehl-neelsen-acid-fast-stain
  - selection:METPO:1000531
  - selection:METPO:1000532
  - selection:METPO:1000533
  - selection:METPO:1000601
  - selection:METPO:1000613
  - selection:METPO:1000629
  - selection:METPO:1000666
  - selection:METPO:1000697
  - selection:METPO:1000698
  - selection:METPO:1000699
  - selection:METPO:1000700
  - selection:METPO:1000701
  - selection:METPO:1000702
  - selection:METPO:1000703
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1005010
  - selection:METPO:1005011
  - selection:METPO:1005012
  - selection:METPO:1005013
  - selection:METPO:1005014
  - selection:METPO:1005015
  - selection:METPO:1005016
  - selection:METPO:1005017
  - selection:METPO:1005018
  - selection:METPO:1005025
  - selection:METPO:1005026
  - selection:METPO:1005027
  - selection:METPO:1005039
  - selection:METPO:1007005
  - selection:METPO:1007062
  - selection:METPO:1007070
  - selection:METPO:1007072
  - selection:METPO:1007073
  - selection:METPO:1007074
  - selection:METPO:1007076
  - selection:METPO:1007077
  - selection:METPO:1007080
  - selection:METPO:1007081
  - selection:METPO:1007082
  - selection:METPO:1007083
  - selection:METPO:1007084
  - selection:METPO:1007085
  - selection:METPO:1007086
  - selection:METPO:1007087
  - selection:METPO:1007088
  - selection:METPO:1007089
  - selection:METPO:1007090
  - selection:METPO:1007091
  - selection:METPO:1007092
  - selection:METPO:2000003
  - selection:METPO:2000004
  - selection:METPO:2000005
  - selection:METPO:2000006
  - selection:METPO:2000011
  - selection:METPO:2000012
  - selection:METPO:2000013
  - selection:METPO:2000016
  - selection:METPO:2000017
  - selection:METPO:2000019
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  evidence_ids:
  - audit-mutation-proofs
  - rights-and-immutability-audit
  - vendored-and-template-gates
findings: []
actions: []
boundary_decisions:
- action: retain
  target_ids:
  - AssayMech:catalase-h2o2-slide-assay
  - AssayMech:oxidase-tmpd-filter-paper-assay
  - AssayMech:christensen-urea-agar-urease-assay
  - AssayMech:kovacs-reagent-indole-assay
  - AssayMech:methyl-red-broth-assay
  - AssayMech:voges-proskauer-barritt-assay
  rationale: Each operational assay provides a sourced reagent/readout protocol distinct
    from its pre-existing ONTOLOGY_ASSAY_CONCEPT counterpart (catalase-test, oxidase-test,
    urease-test, indole-test, methyl-red-test, voges-proskauer-test).
  evidence_ids:
  - metpo-METPO-1007080
  - metpo-METPO-1007081
  - metpo-METPO-1007082
  - metpo-METPO-1005010
  - metpo-METPO-1005013
  - metpo-METPO-1005016
- action: retain
  target_ids:
  - AssayMech:sem-cell-and-colony-morphometry
  - AssayMech:agar-colony-morphology-pigmentation-assay
  rationale: 'Completed split remediated from initial review: sem-cell-and-colony-morphometry
    is narrowed strictly to SEM cellular morphometry (um; METPO:1000666/1000881/1000882,
    retaining its stable minted slug) while agar-colony-morphology-pigmentation-assay
    captures naked-eye solid-agar colony morphology and pigmentation (METPO:1007062/1003021).'
  evidence_ids:
  - src-rahman2025
  - src-oluoch2025
- action: retain
  target_ids:
  - AssayMech:pectinase-iodine-plate-assay
  - AssayMech:polygalacturonase-dns-reducing-sugar-assay
  rationale: 'Completed split remediated from initial review: pectinase-iodine-plate-assay
    covers primary citrus-pectin Lugol''s iodine agar screening (PI = Dh/Dc, substrate
    disappearance), whereas polygalacturonase-dns-reducing-sugar-assay covers secondary
    liquid polygalacturonic-acid DNS spectrophotometry (U/mL, product release with
    heat-inactivated control).'
  evidence_ids:
  - src-oluoch2025
- action: retain
  target_ids:
  - AssayMech:semisolid-agar-oxygen-requirement-assay
  - AssayMech:fluid-thioglycollate-aerobic-anaerobic-growth-assay
  rationale: Distinct operational scopes after removing METPO:1000601 from the pharmacopoeial
    FTM/CASO direct-inoculation sterility growth screen; semisolid 0.6% nutrient agar
    classifies isolate oxygen preference via vertical growth zone.
  evidence_ids:
  - src-oluoch2025
  - src-matinmann2022
  - metpo-METPO-1000601
  - metpo-METPO-2000517
- action: retain
  target_ids:
  - AssayMech:gram-stain-microscopy
  - AssayMech:koh-string-gram-type-assay
  - AssayMech:ziehl-neelsen-acid-fast-stain
  - AssayMech:auramine-o-fluorescence-acid-fast-stain
  rationale: 'Non-overlapping staining and cell-envelope modalities: four-step crystal-violet/safranin
    microscopy vs microscopy-free 3% KOH alkaline lysis string test; brightfield 100x
    oil carbol-fuchsin Ziehl-Neelsen vs 40x dry LED fluorescence auramine microscopy.'
  evidence_ids:
  - src-li2020
  - src-oluoch2025
  - src-dzodanu2019
- action: retain
  target_ids:
  - AssayMech:sim-semisolid-agar-motility-assay
  - AssayMech:soft-agar-swarming-motility-assay
  rationale: 'Distinct motility endpoints: qualitative 3D stab swimming diffusion
    in 0.35% SIM agar vs quantitative 2D surface-swarming radial kinetics (mm, mm/h)
    on 0.4% soft agar.'
  evidence_ids:
  - src-akindolire2025
  - src-pozo2024
- action: retain
  target_ids:
  - AssayMech:hugh-leifson-of-assay
  - AssayMech:carbohydrate-fermentation-durham-assay
  - AssayMech:auxanographic-carbohydrate-assimilation-assay
  - AssayMech:triple-sugar-iron-agar-assay
  - AssayMech:macconkey-lactose-differential-agar-assay
  - AssayMech:mannitol-salt-agar-assay
  - AssayMech:onpg-beta-galactosidase-assay
  rationale: 'Each assay discriminates distinct metabolic/selective axes: paired open/oil-sealed
    O-F, Durham fermentation gas, aerobic sole-carbon assimilation, TSI multi-sugar/H2S/gas,
    MacConkey bile-salt lactose differentiation, MSA halotolerance/mannitol fermentation,
    and enzymatic ONPG cleavage (U/mL).'
  evidence_ids:
  - src-plakar2025
  - src-bitew2023
  - src-chakma2025
  - src-keytimu2026
  - src-vinodhini2025
  - src-hamed2020
- action: retain
  target_ids:
  - AssayMech:water-activity-growth-tolerance-assay
  - AssayMech:hyperosmotic-glucose-tolerance-assay
  - AssayMech:nacl-salinity-growth-tolerance-assay
  rationale: 'Distinct osmotic/salinity stressors and readouts: instrumentally verified
    steady-state glycerol-agar aw (mm/day), severe 60-80% w/w glucose broth dry mass
    (mg), and ionic NaCl salinity OD600 gradient (% w/v).'
  evidence_ids:
  - src-segers2016
  - src-bitew2023
  - src-wu2025
- action: retain
  target_ids:
  - AssayMech:oil-spreading-biosurfactant-assay
  - AssayMech:drop-collapse-biosurfactant-assay
  - AssayMech:emulsification-index-e24-biosurfactant-assay
  - AssayMech:bath-cell-surface-hydrophobicity-assay
  rationale: 'Distinct interfacial phenomena and sensitivities: oil-film clearing
    diameter, qualitative microplate droplet collapse, 24 h emulsion stability E24
    (%), and whole-cell hydrocarbon partitioning %BATH at 400 nm.'
  evidence_ids:
  - src-jui2024
- action: retain
  target_ids:
  - AssayMech:optical-density-od600-growth-assay
  - AssayMech:viable-plate-count-cfu-assay
  - AssayMech:most-probable-number-microplate-assay
  - AssayMech:live-dead-syto9-pi-membrane-integrity-assay
  - AssayMech:resazurin-microplate-viability-assay
  - AssayMech:atp-bioluminescence-viability-assay
  - AssayMech:double-agar-overlay-phage-plaque-assay
  rationale: 'Fundamentally distinct biological endpoints: bulk optical turbidity
    (live+dead), culturable agar CFU, extinction-dilution MPN, membrane permeability
    fluorescence, metabolic redox resorufin RFU, total cellular+extracellular ATP
    RLU, and lytic phage PFU/mL.'
  evidence_ids:
  - src-mira2022
  - src-weitzel2021
  - src-banting2016
  - src-stiefel2015
  - src-tyc2016
  - src-arroyo2017
  - src-acs2020
- action: retain
  target_ids:
  - AssayMech:kirby-bauer-disk-diffusion-assay
  - AssayMech:broth-microdilution-mic-assay
  - AssayMech:antimicrobial-time-kill-kinetic-assay
  - AssayMech:checkerboard-antimicrobial-interaction-assay
  rationale: 'Distinct pharmacodynamic endpoints: agar diffusion inhibition diameter
    (mm), twofold broth MIC/MBC (ug/mL), time-resolved bactericidal kill rate psi
    (CFU/mL, h^-1), and 2D pairwise interaction matrix (% growth, Loewe/Bliss).'
  evidence_ids:
  - src-mills2022
  - src-lallemand2016
  - src-foerster2016
  - src-bellio2021
limitations:
- Full coverage applies to the 149 explicitly declared targets (78 microbiology operational
  assays + 71 METPO inventory rows) at commit 97c58ad, not every assay published in
  microbiology or every term in METPO.
- Operational assay records capture specific primary-study methods and stated limitations
  rather than independently reproduced inter-laboratory performance, universal detection
  limits, or organism-level test outcomes.
- External supplementary files and secondary cited standards (e.g., CLSI M02/M07/M45/M100,
  EUCAST, Ph. Eur. 2.6.1, Wang et al. 1997, Murphy & Riley 1958, bioMerieux inserts,
  Biolog user guides) were not fetched beyond what appears in the 53 retained primary
  PMC JATS XML articles; deferred parameters remain explicit protocol_parameters research
  gaps.
- Several primary sources contain internal discrepancies (e.g., PMC6318097 mm vs cm
  halo units; PMC8200220 Sudan Black B 30% vs 0.3 mg/100 mL and pH 7 vs 12; PMC9469766
  Methods vs Table 3 metal ranges and invalid Table 4 EC50s; PMC11293832 missing oil-spreading
  unit and Petrol/Kerosene Table 2 swap; PMC10590766 72 h vs 48 h and 4 ug/L phenol
  red; PMC12417805 agar 1.8 and Sec 3.2.1 vs Table A1 diameters); each is preserved
  explicitly without silent reconciliation.
- Inside the read-only sandbox, the four independent subagents could not invoke git
  against the parent worktree .git directory outside the workspace or fetch GitHub
  over the network; they inspected exact working-tree bytes verified via SHA-256 against
  curation/source-catalogue.json, while git commit provenance and live just check/check-vendored/check-template/build-site
  gates were executed at commit 97c58ad.
- All 53 cited primary XML files are durably imported into the local private literature
  store (/Users/marcin/Literature via literature ingest, exit 2) and retained in gitignored
  .temp/agy-20261210-microbio/xml/, while Google Drive synchronization failed in the
  current session (literature sync exit 1; publication pending retry).
- Hosted GitHub CI and final merge authorization remain separate release gates; this
  review does not merge the branch or promote record status.
notes:
- Initial cohort commit a74cd45 (76 new microbiology operational assays, 72 METPO
  rows) underwent full four-shard independent adversarial review, which confirmed
  14 distinct major findings and 24 minor findings across records, projections, category
  boundaries, and seed_audit.py.
- Remediation commit db648d4 resolved all confirmed findings via 44 assaymech new-history
  EDIT transactions, 2 split CREATE transactions (agar-colony-morphology-pigmentation-assay
  and polygalacturonase-dns-reducing-sugar-assay), removal of unsupported METPO:2000601
  (71 METPO rows), and 6 seed_audit.py hardening closures with 6/6 fresh-process mutation
  proofs.
- Independent re-review of db648d4 verified all major findings resolved and caught
  residual minor projection-key ('curator_facts' vs 'facts') and wording notes; final
  polish commit 97c58ad resolved every residual note via 9 EDIT transactions and projection
  normalization, after which all four independent reviewers signed off with zero open
  findings.
- No previous structured scientific review is modified or superseded; 20261109T025518Z-independent-initial-assay-seed
  remains byte-for-byte intact.
related_reviews:
- repository: CultureBotAI/AssayMech
  review_id: 20261109T025518Z-independent-initial-assay-seed
  relationship: extends_corpus_beyond_initial_seed
tags:
- microbiology
- operational-assays
- independent-review
- adversarial-rereview
- scientific-review
- bounded-selection
```
