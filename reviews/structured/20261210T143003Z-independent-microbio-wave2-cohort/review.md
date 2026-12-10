# Independent adversarial scientific review of the 61-assay Wave 2 microbiology cohort and 93-row METPO inventory

- Review: 20261210T143003Z-independent-microbio-wave2-cohort
- Repository: CultureBotAI/AssayMech
- Started UTC: 2026-12-10T13:45:00Z
- Finished UTC: 2026-12-10T14:30:03Z
- Reviewer: Independent four-agent read-only adversarial review and re-review panel (Gemini 4 Neon) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 61 Wave 2 operational microbiology characterization assays (backed by 60 unique primary CC-BY PMC JATS XML articles) and all 93 rows of curation/metpo-role-inventory.json were independently audited against raw XMLs and pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f. All 7 Blocker AST METPO:2000064/2000065 polarity inversions, 42 Major findings (8 METPO overclaim removals, 24 verbatim XML/locator corrections, controls/endpoint scope corrections), and actionable Minor findings were remediated via 54 append-only assaymech new-history EDIT transactions and verified resolved by an independent read-only re-reviewer at commit 2d93b4f (0 residual Blocker/Major findings, 148/148 valid records, 299 passing tests, 149 static site pages, and all 22 governed artifacts unchanged).

## Scope And Provenance

All 61 newly added Wave 2 operational microbiology characterization assay records plus all 93 rows of the expanded bounded METPO role inventory at commit 2d93b4f, audited together with all 60 Wave 2 primary JATS XML sources, source projections, append-only history sidecars, and updated seed_audit.py / test_seed_evidence.py gates.

Selection: All 61 Wave 2 data/assays/*.yaml records added between commits 3e3e42a and 2d93b4f plus /rows/0 through /rows/92 in curation/metpo-role-inventory.json at commit 2d93b4f.
Coverage: full; 154 reviewed / 154 in the declared population.
Source: git_commit at Git base 2d93b4fb97d915b4e27e2d75241ae12c49fc0779.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| AssayMech:abts-spectrophotometric-laccase-assay | data/assays/abts-spectrophotometric-laccase-assay.yaml | maintained | ABTS 420 nm spectrophotometric laccase oxidation assay |
| AssayMech:acc-deaminase-dnph-colorimetric-assay | data/assays/acc-deaminase-dnph-colorimetric-assay.yaml | maintained | Dworkin-Foster ACC sole-nitrogen DNPH 540 nm ACC deaminase colorimetric assay |
| AssayMech:acetylene-block-n2o-denitrification-assay | data/assays/acetylene-block-n2o-denitrification-assay.yaml | maintained | Acetylene-inhibition (C2H2 block) headspace GC N2O potential denitrification assay |
| AssayMech:adler-capillary-chemotaxis-assay | data/assays/adler-capillary-chemotaxis-assay.yaml | maintained | Modified Adler 1-uL capillary bacterial chemotaxis CFU assay |
| AssayMech:aerobic-methanotrophy-headspace-gc-assay | data/assays/aerobic-methanotrophy-headspace-gc-assay.yaml | maintained | Nitrate mineral salts (NMS) serum-bottle headspace GC-FID methane-oxidation assay |
| AssayMech:ahl-chromobacterium-cv026-biosensor-assay | data/assays/ahl-chromobacterium-cv026-biosensor-assay.yaml | maintained | Chromobacterium violaceum CV026 parallel-streak AHL quorum-sensing biosensor assay |
| AssayMech:arginine-dihydrolase-mineral-oil-assay | data/assays/arginine-dihydrolase-mineral-oil-assay.yaml | maintained | Mineral-oil-overlaid arginine dihydrolase tube assay |
| AssayMech:autoaggregation-spectrophotometric-assay | data/assays/autoaggregation-spectrophotometric-assay.yaml | maintained | Spectrophotometric 2-hour PBS suspension microbial auto-aggregation assay |
| AssayMech:auxotrophy-minimal-medium-rescue-assay | data/assays/auxotrophy-minimal-medium-rescue-assay.yaml | maintained | 96-well M9 minimal-medium nutrient-omission and growth-factor rescue auxotrophy assay |
| AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay | data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml | maintained | Acetone-methanol extraction reversed-phase HPLC-DAD bacteriochlorophyll and carotenoid assay |
| AssayMech:bacteriocin-cfs-agar-well-diffusion-assay | data/assays/bacteriocin-cfs-agar-well-diffusion-assay.yaml | maintained | pH-neutralized, heat- and catalase-treated CFS agar well-diffusion bacteriocin screening assay |
| AssayMech:batch-ammonia-oxidation-nitrification-assay | data/assays/batch-ammonia-oxidation-nitrification-assay.yaml | maintained | Batch freshwater-medium Griess/indophenol ammonia-oxidation (nitrification) kinetic assay |
| AssayMech:bile-esculin-azide-agar-assay | data/assays/bile-esculin-azide-agar-assay.yaml | maintained | Bile Esculin Azide (BEA) selective-differential agar assay |
| AssayMech:birchwood-xylan-congo-red-xylanase-assay | data/assays/birchwood-xylan-congo-red-xylanase-assay.yaml | maintained | Birchwood xylan Congo-red agar xylanase clearance plate assay |
| AssayMech:candida-serum-germ-tube-assay | data/assays/candida-serum-germ-tube-assay.yaml | maintained | Fetal bovine serum Candida germ tube microscopy assay |
| AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay | data/assays/chemolithotrophic-sulfur-oxidation-ic-assay.yaml | maintained | Ion-chromatography sulfate production and acidification chemolithotrophic sulfur-oxidation assay |
| AssayMech:clark-electrode-oxygen-respiration-assay | data/assays/clark-electrode-oxygen-respiration-assay.yaml | maintained | Hansatech Clark-type polarographic oxygraph microbial oxygen-respiration assay |
| AssayMech:colloidal-chitin-lugols-chitinase-assay | data/assays/colloidal-chitin-lugols-chitinase-assay.yaml | maintained | Colloidal chitin agar Lugol's iodine chitinase hydrolysis plate assay |
| AssayMech:congo-red-rdar-colony-biofilm-assay | data/assays/congo-red-rdar-colony-biofilm-assay.yaml | maintained | Salt-free Congo red and Coomassie blue rdar colony biofilm morphotype assay |
| AssayMech:dapi-epifluorescence-total-cell-count-assay | data/assays/dapi-epifluorescence-total-cell-count-assay.yaml | maintained | Formaldehyde-fixed 0.2 um polycarbonate filter DAPI epifluorescence microbial count assay |
| AssayMech:dna-gc-content-hplc-nucleoside-assay | data/assays/dna-gc-content-hplc-nucleoside-assay.yaml | maintained | Nuclease P1 digestion reversed-phase HPLC-UV (270 nm) genomic DNA G+C content assay |
| AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay | data/assays/egg-yolk-mcclung-toabe-lecithinase-assay.yaml | maintained | McClung-Toabe egg yolk agar lecithinase plate assay |
| AssayMech:endospore-germination-od600-kinetics-assay | data/assays/endospore-germination-od600-kinetics-assay.yaml | maintained | 96-well microplate heat-activated endospore L-alanine germination OD600 reduction kinetics assay |
| AssayMech:eps-phenol-sulfuric-microplate-assay | data/assays/eps-phenol-sulfuric-microplate-assay.yaml | maintained | Ethanol-precipitated exopolysaccharide (EPS) phenol-sulfuric acid 490 nm microplate assay |
| AssayMech:esbl-combination-disk-confirmation-assay | data/assays/esbl-combination-disk-confirmation-assay.yaml | maintained | CLSI cephalosporin-clavulanate combination disk ESBL confirmation assay |
| AssayMech:etest-gradient-strip-mic-assay | data/assays/etest-gradient-strip-mic-assay.yaml | maintained | ETEST antimicrobial gradient-diffusion strip MIC assay |
| AssayMech:fame-midi-gc-chemotaxonomy-assay | data/assays/fame-midi-gc-chemotaxonomy-assay.yaml | maintained | MIDI Sherlock cellular fatty acid methyl ester (FAME) GC chemotaxonomy assay |
| AssayMech:filter-mating-conjugation-frequency-assay | data/assays/filter-mating-conjugation-frequency-assay.yaml | maintained | 0.22-um membrane filter-mating bacterial plasmid conjugation frequency assay |
| AssayMech:flow-cytometry-pi-viability-assay | data/assays/flow-cytometry-pi-viability-assay.yaml | maintained | Propidium iodide (35 uM) single-dye flow cytometry microbial membrane-integrity viability assay |
| AssayMech:ftir-biotyper-whole-cell-typing-assay | data/assays/ftir-biotyper-whole-cell-typing-assay.yaml | maintained | Bruker IR Biotyper transmission FTIR whole-cell bacterial strain-typing assay |
| AssayMech:gravimetric-dry-cell-weight-od600-assay | data/assays/gravimetric-dry-cell-weight-od600-assay.yaml | maintained | Oven-dried gravimetric dry cell weight (DCW) and OD600 biomass calibration assay |
| AssayMech:hungate-roll-tube-anaerobic-isolation-assay | data/assays/hungate-roll-tube-anaerobic-isolation-assay.yaml | maintained | Hungate roll-tube strict-anaerobic colony isolation assay |
| AssayMech:hydrocarbon-degradation-2-6-dcpip-assay | data/assays/hydrocarbon-degradation-2-6-dcpip-assay.yaml | maintained | Bushnell-Haas 2,6-DCPIP 609 nm redox-indicator hydrocarbon-degradation screening assay |
| AssayMech:hydrogenotrophic-methanogenesis-gc-assay | data/assays/hydrogenotrophic-methanogenesis-gc-assay.yaml | maintained | Headspace GC-TCD hydrogenotrophic methanogenesis (CH4 production rate) serum-bottle assay |
| AssayMech:hypermucoviscosity-string-test-assay | data/assays/hypermucoviscosity-string-test-assay.yaml | maintained | Colony loop-stretch hypermucoviscosity string test assay |
| AssayMech:inorganic-sulfur-disproportionation-assay | data/assays/inorganic-sulfur-disproportionation-assay.yaml | maintained | Anaerobic ferrihydrite-scavenged ion-chromatography and ferrozine inorganic sulfur disproportionation assay |
| AssayMech:isothermal-microcalorimetry-tam-growth-assay | data/assays/isothermal-microcalorimetry-tam-growth-assay.yaml | maintained | TAM III 48-channel isothermal batch microcalorimetry microbial growth and susceptibility assay |
| AssayMech:l-asparaginase-phenol-red-plate-assay | data/assays/l-asparaginase-phenol-red-plate-assay.yaml | maintained | Phenol-red Czapek-Dox L-asparaginase agar plate screening assay |
| AssayMech:maldi-tof-blood-culture-identification-assay | data/assays/maldi-tof-blood-culture-identification-assay.yaml | maintained | Direct-from-blood-culture MALDI-TOF MS microbial protein-fingerprint identification assay |
| AssayMech:mbec-calgary-peg-biofilm-assay | data/assays/mbec-calgary-peg-biofilm-assay.yaml | maintained | Calgary Biofilm Device (96-peg lid) Minimum Biofilm Eradication Concentration (MBEC) assay |
| AssayMech:mcim-ecim-carbapenemase-inactivation-assay | data/assays/mcim-ecim-carbapenemase-inactivation-assay.yaml | maintained | Modified and EDTA-modified carbapenem inactivation method (mCIM/eCIM) assay |
| AssayMech:natural-competence-transformation-frequency-assay | data/assays/natural-competence-transformation-frequency-assay.yaml | maintained | Inducible-competence genomic-DNA natural transformation frequency CFU assay |
| AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay | data/assays/nitrocefin-ampc-betalactamase-kinetic-assay.yaml | maintained | Cell-free nitrocefin 490 nm recombinant AmpC beta-lactamase inhibition kinetic assay |
| AssayMech:novobiocin-disk-susceptibility-assay | data/assays/novobiocin-disk-susceptibility-assay.yaml | maintained | 5 ug novobiocin disk diffusion susceptibility assay |
| AssayMech:o129-vibriostatic-disk-susceptibility-assay | data/assays/o129-vibriostatic-disk-susceptibility-assay.yaml | maintained | Vibriostatic agent O/129 (10 ug and 150 ug) susceptibility assay |
| AssayMech:optochin-disk-susceptibility-assay | data/assays/optochin-disk-susceptibility-assay.yaml | maintained | Optochin disk susceptibility blood-agar identification assay |
| AssayMech:phage-adsorption-rate-kinetics-assay | data/assays/phage-adsorption-rate-kinetics-assay.yaml | maintained | Chloramphenicol-arrested bacteriophage adsorption rate constant (k) and endpoint kinetics assay |
| AssayMech:phage-one-step-growth-burst-size-assay | data/assays/phage-one-step-growth-burst-size-assay.yaml | maintained | Bacteriophage one-step growth curve latent-period and burst-size plaque assay |
| AssayMech:phb-crotonic-acid-uv-235nm-assay | data/assays/phb-crotonic-acid-uv-235nm-assay.yaml | maintained | Sodium-hypochlorite extraction crotonic acid 235 nm UV polyhydroxybutyrate (PHB) assay |
| AssayMech:pnpp-acid-phosphatase-colorimetric-assay | data/assays/pnpp-acid-phosphatase-colorimetric-assay.yaml | maintained | p-Nitrophenyl phosphate (pNPP) 405 nm acid phosphatase colorimetric assay |
| AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay | data/assays/pseudomonas-pyocyanin-chloroform-extraction-assay.yaml | maintained | Chloroform and 0.2 N HCl pyocyanin 520 nm spectrophotometric extraction assay |
| AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay | data/assays/respiratory-quinone-hplc-chemotaxonomy-assay.yaml | maintained | Reversed-phase HPLC-DAD (275 nm) respiratory quinone chemotaxonomy assay |
| AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay | data/assays/simulated-gastric-intestinal-acid-bile-survival-assay.yaml | maintained | Simulated gastric fluid (pH 2.5 pepsin) and intestinal fluid (3% ox-gall pancreatin) CFU survival assay |
| AssayMech:sodium-phytate-cobalt-chloride-phytase-assay | data/assays/sodium-phytate-cobalt-chloride-phytase-assay.yaml | maintained | Modified Chalmers sodium-phytate cobalt-chloride counterstain phytase plate assay |
| AssayMech:sole-nitrogen-source-minimal-growth-assay | data/assays/sole-nitrogen-source-minimal-growth-assay.yaml | maintained | Defined minimal-medium OD600 sole-nitrogen-source utilization growth-rate assay |
| AssayMech:subsurface-agar-stab-twitching-motility-assay | data/assays/subsurface-agar-stab-twitching-motility-assay.yaml | maintained | Subsurface 1% LB agar-plastic stab crystal-violet twitching motility assay |
| AssayMech:sulfate-reduction-srb-batch-assay | data/assays/sulfate-reduction-srb-batch-assay.yaml | maintained | Anaerobic batch turbidimetric-sulfate and methylene-blue-sulfide sulfate-reduction (SRB) assay |
| AssayMech:surface-desiccation-survival-cfu-assay | data/assays/surface-desiccation-survival-cfu-assay.yaml | maintained | Controlled 31% RH glass-coverslip long-term bacterial desiccation survival CFU assay |
| AssayMech:tellurite-enzymatic-reduction-500nm-assay | data/assays/tellurite-enzymatic-reduction-500nm-assay.yaml | maintained | Cell-free extract NADH/NADPH-dependent potassium tellurite (K2TeO3) 500 nm reduction assay |
| AssayMech:tween-80-calcium-opacity-lipase-assay | data/assays/tween-80-calcium-opacity-lipase-assay.yaml | maintained | Tween 80 calcium-chloride agar opacity lipase/esterase assay |
| AssayMech:wet-heat-spore-d-value-inactivation-assay | data/assays/wet-heat-spore-d-value-inactivation-assay.yaml | maintained | Thermostatic water-bath thermal-death-tube wet-heat spore D-value and z-value inactivation assay |
| selection:METPO:1000127 | curation/metpo-role-inventory.json # /rows/0 | snapshot_row | GC content |
| selection:METPO:1000429 | curation/metpo-role-inventory.json # /rows/1 | snapshot_row | GC low |
| selection:METPO:1000430 | curation/metpo-role-inventory.json # /rows/2 | snapshot_row | GC mid1 |
| selection:METPO:1000431 | curation/metpo-role-inventory.json # /rows/3 | snapshot_row | GC mid2 |
| selection:METPO:1000432 | curation/metpo-role-inventory.json # /rows/4 | snapshot_row | GC high |
| selection:METPO:1000531 | curation/metpo-role-inventory.json # /rows/5 | snapshot_row | pH phenotype with numerical limits |
| selection:METPO:1000532 | curation/metpo-role-inventory.json # /rows/6 | snapshot_row | salinity phenotype with numerical limits |
| selection:METPO:1000533 | curation/metpo-role-inventory.json # /rows/7 | snapshot_row | temperature phenotype with numerical limits |
| selection:METPO:1000601 | curation/metpo-role-inventory.json # /rows/8 | snapshot_row | oxygen preference |
| selection:METPO:1000613 | curation/metpo-role-inventory.json # /rows/9 | snapshot_row | temperature preference |
| selection:METPO:1000629 | curation/metpo-role-inventory.json # /rows/10 | snapshot_row | halophily preference |
| selection:METPO:1000631 | curation/metpo-role-inventory.json # /rows/11 | snapshot_row | trophic type |
| selection:METPO:1000666 | curation/metpo-role-inventory.json # /rows/12 | snapshot_row | cell shape |
| selection:METPO:1000697 | curation/metpo-role-inventory.json # /rows/13 | snapshot_row | gram stain |
| selection:METPO:1000698 | curation/metpo-role-inventory.json # /rows/14 | snapshot_row | gram positive |
| selection:METPO:1000699 | curation/metpo-role-inventory.json # /rows/15 | snapshot_row | gram negative |
| selection:METPO:1000700 | curation/metpo-role-inventory.json # /rows/16 | snapshot_row | gram variable |
| selection:METPO:1000701 | curation/metpo-role-inventory.json # /rows/17 | snapshot_row | motility |
| selection:METPO:1000702 | curation/metpo-role-inventory.json # /rows/18 | snapshot_row | motile |
| selection:METPO:1000703 | curation/metpo-role-inventory.json # /rows/19 | snapshot_row | non motile |
| selection:METPO:1000801 | curation/metpo-role-inventory.json # /rows/20 | snapshot_row | Aerobic respiration |
| selection:METPO:1000802 | curation/metpo-role-inventory.json # /rows/21 | snapshot_row | Anaerobic respiration |
| selection:METPO:1000806 | curation/metpo-role-inventory.json # /rows/22 | snapshot_row | Disproportionation |
| selection:METPO:1000844 | curation/metpo-role-inventory.json # /rows/23 | snapshot_row | Methanogenesis |
| selection:METPO:1000870 | curation/metpo-role-inventory.json # /rows/24 | snapshot_row | sporulation |
| selection:METPO:1000871 | curation/metpo-role-inventory.json # /rows/25 | snapshot_row | spore forming |
| selection:METPO:1000872 | curation/metpo-role-inventory.json # /rows/26 | snapshot_row | non-spore forming |
| selection:METPO:1000881 | curation/metpo-role-inventory.json # /rows/27 | snapshot_row | cell length |
| selection:METPO:1000882 | curation/metpo-role-inventory.json # /rows/28 | snapshot_row | cell width |
| selection:METPO:1003000 | curation/metpo-role-inventory.json # /rows/29 | snapshot_row | pH growth preference |
| selection:METPO:1003021 | curation/metpo-role-inventory.json # /rows/30 | snapshot_row | pigmentation |
| selection:METPO:1005001 | curation/metpo-role-inventory.json # /rows/31 | snapshot_row | nitrification |
| selection:METPO:1005010 | curation/metpo-role-inventory.json # /rows/32 | snapshot_row | indole test |
| selection:METPO:1005011 | curation/metpo-role-inventory.json # /rows/33 | snapshot_row | indole test positive |
| selection:METPO:1005012 | curation/metpo-role-inventory.json # /rows/34 | snapshot_row | indole test negative |
| selection:METPO:1005013 | curation/metpo-role-inventory.json # /rows/35 | snapshot_row | methyl red test |
| selection:METPO:1005014 | curation/metpo-role-inventory.json # /rows/36 | snapshot_row | methyl red test positive |
| selection:METPO:1005015 | curation/metpo-role-inventory.json # /rows/37 | snapshot_row | methyl red test negative |
| selection:METPO:1005016 | curation/metpo-role-inventory.json # /rows/38 | snapshot_row | Voges-Proskauer test |
| selection:METPO:1005017 | curation/metpo-role-inventory.json # /rows/39 | snapshot_row | Voges-Proskauer test positive |
| selection:METPO:1005018 | curation/metpo-role-inventory.json # /rows/40 | snapshot_row | Voges-Proskauer test negative |
| selection:METPO:1005025 | curation/metpo-role-inventory.json # /rows/41 | snapshot_row | hemolysis |
| selection:METPO:1005026 | curation/metpo-role-inventory.json # /rows/42 | snapshot_row | hemolytic |
| selection:METPO:1005027 | curation/metpo-role-inventory.json # /rows/43 | snapshot_row | non-hemolytic |
| selection:METPO:1005038 | curation/metpo-role-inventory.json # /rows/44 | snapshot_row | denitrification |
| selection:METPO:1005039 | curation/metpo-role-inventory.json # /rows/45 | snapshot_row | nitrogen fixation |
| selection:METPO:1007005 | curation/metpo-role-inventory.json # /rows/46 | snapshot_row | flagellar arrangement |
| selection:METPO:1007062 | curation/metpo-role-inventory.json # /rows/47 | snapshot_row | colony morphology |
| selection:METPO:1007070 | curation/metpo-role-inventory.json # /rows/48 | snapshot_row | pressure tolerance |
| selection:METPO:1007072 | curation/metpo-role-inventory.json # /rows/49 | snapshot_row | radiation tolerance |
| selection:METPO:1007073 | curation/metpo-role-inventory.json # /rows/50 | snapshot_row | osmotic tolerance |
| selection:METPO:1007074 | curation/metpo-role-inventory.json # /rows/51 | snapshot_row | metal tolerance |
| selection:METPO:1007076 | curation/metpo-role-inventory.json # /rows/52 | snapshot_row | capsule presence |
| selection:METPO:1007077 | curation/metpo-role-inventory.json # /rows/53 | snapshot_row | biofilm formation capability |
| selection:METPO:1007080 | curation/metpo-role-inventory.json # /rows/54 | snapshot_row | catalase test |
| selection:METPO:1007081 | curation/metpo-role-inventory.json # /rows/55 | snapshot_row | oxidase test |
| selection:METPO:1007082 | curation/metpo-role-inventory.json # /rows/56 | snapshot_row | urease test |
| selection:METPO:1007083 | curation/metpo-role-inventory.json # /rows/57 | snapshot_row | catalase positive |
| selection:METPO:1007084 | curation/metpo-role-inventory.json # /rows/58 | snapshot_row | catalase negative |
| selection:METPO:1007085 | curation/metpo-role-inventory.json # /rows/59 | snapshot_row | oxidase positive |
| selection:METPO:1007086 | curation/metpo-role-inventory.json # /rows/60 | snapshot_row | oxidase negative |
| selection:METPO:1007087 | curation/metpo-role-inventory.json # /rows/61 | snapshot_row | urease positive |
| selection:METPO:1007088 | curation/metpo-role-inventory.json # /rows/62 | snapshot_row | urease negative |
| selection:METPO:1007089 | curation/metpo-role-inventory.json # /rows/63 | snapshot_row | coagulase activity |
| selection:METPO:1007090 | curation/metpo-role-inventory.json # /rows/64 | snapshot_row | coagulase positive |
| selection:METPO:1007091 | curation/metpo-role-inventory.json # /rows/65 | snapshot_row | coagulase negative |
| selection:METPO:1007092 | curation/metpo-role-inventory.json # /rows/66 | snapshot_row | xerophilic phenotype |
| selection:METPO:2000002 | curation/metpo-role-inventory.json # /rows/67 | snapshot_row | assimilates |
| selection:METPO:2000003 | curation/metpo-role-inventory.json # /rows/68 | snapshot_row | builds acid from |
| selection:METPO:2000004 | curation/metpo-role-inventory.json # /rows/69 | snapshot_row | builds base from |
| selection:METPO:2000005 | curation/metpo-role-inventory.json # /rows/70 | snapshot_row | builds gas from |
| selection:METPO:2000006 | curation/metpo-role-inventory.json # /rows/71 | snapshot_row | uses as carbon source |
| selection:METPO:2000007 | curation/metpo-role-inventory.json # /rows/72 | snapshot_row | degrades |
| selection:METPO:2000008 | curation/metpo-role-inventory.json # /rows/73 | snapshot_row | uses as electron acceptor |
| selection:METPO:2000009 | curation/metpo-role-inventory.json # /rows/74 | snapshot_row | uses as electron donor |
| selection:METPO:2000010 | curation/metpo-role-inventory.json # /rows/75 | snapshot_row | uses as energy source |
| selection:METPO:2000011 | curation/metpo-role-inventory.json # /rows/76 | snapshot_row | ferments |
| selection:METPO:2000012 | curation/metpo-role-inventory.json # /rows/77 | snapshot_row | uses for growth |
| selection:METPO:2000013 | curation/metpo-role-inventory.json # /rows/78 | snapshot_row | hydrolyzes |
| selection:METPO:2000014 | curation/metpo-role-inventory.json # /rows/79 | snapshot_row | uses as nitrogen source |
| selection:METPO:2000016 | curation/metpo-role-inventory.json # /rows/80 | snapshot_row | oxidizes |
| selection:METPO:2000017 | curation/metpo-role-inventory.json # /rows/81 | snapshot_row | reduces |
| selection:METPO:2000018 | curation/metpo-role-inventory.json # /rows/82 | snapshot_row | requires for growth |
| selection:METPO:2000019 | curation/metpo-role-inventory.json # /rows/83 | snapshot_row | uses for respiration |
| selection:METPO:2000049 | curation/metpo-role-inventory.json # /rows/84 | snapshot_row | uses for anaerobic growth |
| selection:METPO:2000064 | curation/metpo-role-inventory.json # /rows/85 | snapshot_row | tolerates |
| selection:METPO:2000065 | curation/metpo-role-inventory.json # /rows/86 | snapshot_row | does not tolerate |
| selection:METPO:2000200 | curation/metpo-role-inventory.json # /rows/87 | snapshot_row | disproportionates |
| selection:METPO:2000202 | curation/metpo-role-inventory.json # /rows/88 | snapshot_row | produces |
| selection:METPO:2000210 | curation/metpo-role-inventory.json # /rows/89 | snapshot_row | accumulates |
| selection:METPO:2000302 | curation/metpo-role-inventory.json # /rows/90 | snapshot_row | shows activity of |
| selection:METPO:2000517 | curation/metpo-role-inventory.json # /rows/91 | snapshot_row | grows in |
| selection:METPO:2000601 | curation/metpo-role-inventory.json # /rows/92 | snapshot_row | denitrifies |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, records, seed audit, and pytest gate | passed | True | AssayMech:abts-spectrophotometric-laccase-assay, AssayMech:acc-deaminase-dnph-colorimetric-assay, AssayMech:acetylene-block-n2o-denitrification-assay, AssayMech:adler-capillary-chemotaxis-assay, AssayMech:aerobic-methanotrophy-headspace-gc-assay, AssayMech:ahl-chromobacterium-cv026-biosensor-assay, AssayMech:arginine-dihydrolase-mineral-oil-assay, AssayMech:autoaggregation-spectrophotometric-assay, AssayMech:auxotrophy-minimal-medium-rescue-assay, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:bacteriocin-cfs-agar-well-diffusion-assay, AssayMech:batch-ammonia-oxidation-nitrification-assay, AssayMech:bile-esculin-azide-agar-assay, AssayMech:birchwood-xylan-congo-red-xylanase-assay, AssayMech:candida-serum-germ-tube-assay, AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay, AssayMech:clark-electrode-oxygen-respiration-assay, AssayMech:colloidal-chitin-lugols-chitinase-assay, AssayMech:congo-red-rdar-colony-biofilm-assay, AssayMech:dapi-epifluorescence-total-cell-count-assay, AssayMech:dna-gc-content-hplc-nucleoside-assay, AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay, AssayMech:endospore-germination-od600-kinetics-assay, AssayMech:eps-phenol-sulfuric-microplate-assay, AssayMech:esbl-combination-disk-confirmation-assay, AssayMech:etest-gradient-strip-mic-assay, AssayMech:fame-midi-gc-chemotaxonomy-assay, AssayMech:filter-mating-conjugation-frequency-assay, AssayMech:flow-cytometry-pi-viability-assay, AssayMech:ftir-biotyper-whole-cell-typing-assay, AssayMech:gravimetric-dry-cell-weight-od600-assay, AssayMech:hungate-roll-tube-anaerobic-isolation-assay, AssayMech:hydrocarbon-degradation-2-6-dcpip-assay, AssayMech:hydrogenotrophic-methanogenesis-gc-assay, AssayMech:hypermucoviscosity-string-test-assay, AssayMech:inorganic-sulfur-disproportionation-assay, AssayMech:isothermal-microcalorimetry-tam-growth-assay, AssayMech:l-asparaginase-phenol-red-plate-assay, AssayMech:maldi-tof-blood-culture-identification-assay, AssayMech:mbec-calgary-peg-biofilm-assay, AssayMech:mcim-ecim-carbapenemase-inactivation-assay, AssayMech:natural-competence-transformation-frequency-assay, AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay, AssayMech:novobiocin-disk-susceptibility-assay, AssayMech:o129-vibriostatic-disk-susceptibility-assay, AssayMech:optochin-disk-susceptibility-assay, AssayMech:phage-adsorption-rate-kinetics-assay, AssayMech:phage-one-step-growth-burst-size-assay, AssayMech:phb-crotonic-acid-uv-235nm-assay, AssayMech:pnpp-acid-phosphatase-colorimetric-assay, AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay, AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay, AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay, AssayMech:sodium-phytate-cobalt-chloride-phytase-assay, AssayMech:sole-nitrogen-source-minimal-growth-assay, AssayMech:subsurface-agar-stab-twitching-motility-assay, AssayMech:sulfate-reduction-srb-batch-assay, AssayMech:surface-desiccation-survival-cfu-assay, AssayMech:tellurite-enzymatic-reduction-500nm-assay, AssayMech:tween-80-calcium-opacity-lipase-assay, AssayMech:wet-heat-spore-d-value-inactivation-assay, selection:METPO:1000127, selection:METPO:1000429, selection:METPO:1000430, selection:METPO:1000431, selection:METPO:1000432, selection:METPO:1000531, selection:METPO:1000532, selection:METPO:1000533, selection:METPO:1000601, selection:METPO:1000613, selection:METPO:1000629, selection:METPO:1000631, selection:METPO:1000666, selection:METPO:1000697, selection:METPO:1000698, selection:METPO:1000699, selection:METPO:1000700, selection:METPO:1000701, selection:METPO:1000702, selection:METPO:1000703, selection:METPO:1000801, selection:METPO:1000802, selection:METPO:1000806, selection:METPO:1000844, selection:METPO:1000870, selection:METPO:1000871, selection:METPO:1000872, selection:METPO:1000881, selection:METPO:1000882, selection:METPO:1003000, selection:METPO:1003021, selection:METPO:1005001, selection:METPO:1005010, selection:METPO:1005011, selection:METPO:1005012, selection:METPO:1005013, selection:METPO:1005014, selection:METPO:1005015, selection:METPO:1005016, selection:METPO:1005017, selection:METPO:1005018, selection:METPO:1005025, selection:METPO:1005026, selection:METPO:1005027, selection:METPO:1005038, selection:METPO:1005039, selection:METPO:1007005, selection:METPO:1007062, selection:METPO:1007070, selection:METPO:1007072, selection:METPO:1007073, selection:METPO:1007074, selection:METPO:1007076, selection:METPO:1007077, selection:METPO:1007080, selection:METPO:1007081, selection:METPO:1007082, selection:METPO:1007083, selection:METPO:1007084, selection:METPO:1007085, selection:METPO:1007086, selection:METPO:1007087, selection:METPO:1007088, selection:METPO:1007089, selection:METPO:1007090, selection:METPO:1007091, selection:METPO:1007092, selection:METPO:2000002, selection:METPO:2000003, selection:METPO:2000004, selection:METPO:2000005, selection:METPO:2000006, selection:METPO:2000007, selection:METPO:2000008, selection:METPO:2000009, selection:METPO:2000010, selection:METPO:2000011, selection:METPO:2000012, selection:METPO:2000013, selection:METPO:2000014, selection:METPO:2000016, selection:METPO:2000017, selection:METPO:2000018, selection:METPO:2000019, selection:METPO:2000049, selection:METPO:2000064, selection:METPO:2000065, selection:METPO:2000200, selection:METPO:2000202, selection:METPO:2000210, selection:METPO:2000302, selection:METPO:2000517, selection:METPO:2000601 | ruff passed, assaymech validate passed 148 records, seed_audit returned 148/93/122/4, pytest 299 passed and 3 skipped. |
| Governed vendored artifact sync verification | passed | True | AssayMech:abts-spectrophotometric-laccase-assay, AssayMech:acc-deaminase-dnph-colorimetric-assay, AssayMech:acetylene-block-n2o-denitrification-assay, AssayMech:adler-capillary-chemotaxis-assay, AssayMech:aerobic-methanotrophy-headspace-gc-assay, AssayMech:ahl-chromobacterium-cv026-biosensor-assay, AssayMech:arginine-dihydrolase-mineral-oil-assay, AssayMech:autoaggregation-spectrophotometric-assay, AssayMech:auxotrophy-minimal-medium-rescue-assay, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:bacteriocin-cfs-agar-well-diffusion-assay, AssayMech:batch-ammonia-oxidation-nitrification-assay, AssayMech:bile-esculin-azide-agar-assay, AssayMech:birchwood-xylan-congo-red-xylanase-assay, AssayMech:candida-serum-germ-tube-assay, AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay, AssayMech:clark-electrode-oxygen-respiration-assay, AssayMech:colloidal-chitin-lugols-chitinase-assay, AssayMech:congo-red-rdar-colony-biofilm-assay, AssayMech:dapi-epifluorescence-total-cell-count-assay, AssayMech:dna-gc-content-hplc-nucleoside-assay, AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay, AssayMech:endospore-germination-od600-kinetics-assay, AssayMech:eps-phenol-sulfuric-microplate-assay, AssayMech:esbl-combination-disk-confirmation-assay, AssayMech:etest-gradient-strip-mic-assay, AssayMech:fame-midi-gc-chemotaxonomy-assay, AssayMech:filter-mating-conjugation-frequency-assay, AssayMech:flow-cytometry-pi-viability-assay, AssayMech:ftir-biotyper-whole-cell-typing-assay, AssayMech:gravimetric-dry-cell-weight-od600-assay, AssayMech:hungate-roll-tube-anaerobic-isolation-assay, AssayMech:hydrocarbon-degradation-2-6-dcpip-assay, AssayMech:hydrogenotrophic-methanogenesis-gc-assay, AssayMech:hypermucoviscosity-string-test-assay, AssayMech:inorganic-sulfur-disproportionation-assay, AssayMech:isothermal-microcalorimetry-tam-growth-assay, AssayMech:l-asparaginase-phenol-red-plate-assay, AssayMech:maldi-tof-blood-culture-identification-assay, AssayMech:mbec-calgary-peg-biofilm-assay, AssayMech:mcim-ecim-carbapenemase-inactivation-assay, AssayMech:natural-competence-transformation-frequency-assay, AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay, AssayMech:novobiocin-disk-susceptibility-assay, AssayMech:o129-vibriostatic-disk-susceptibility-assay, AssayMech:optochin-disk-susceptibility-assay, AssayMech:phage-adsorption-rate-kinetics-assay, AssayMech:phage-one-step-growth-burst-size-assay, AssayMech:phb-crotonic-acid-uv-235nm-assay, AssayMech:pnpp-acid-phosphatase-colorimetric-assay, AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay, AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay, AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay, AssayMech:sodium-phytate-cobalt-chloride-phytase-assay, AssayMech:sole-nitrogen-source-minimal-growth-assay, AssayMech:subsurface-agar-stab-twitching-motility-assay, AssayMech:sulfate-reduction-srb-batch-assay, AssayMech:surface-desiccation-survival-cfu-assay, AssayMech:tellurite-enzymatic-reduction-500nm-assay, AssayMech:tween-80-calcium-opacity-lipase-assay, AssayMech:wet-heat-spore-d-value-inactivation-assay, selection:METPO:1000127, selection:METPO:1000429, selection:METPO:1000430, selection:METPO:1000431, selection:METPO:1000432, selection:METPO:1000531, selection:METPO:1000532, selection:METPO:1000533, selection:METPO:1000601, selection:METPO:1000613, selection:METPO:1000629, selection:METPO:1000631, selection:METPO:1000666, selection:METPO:1000697, selection:METPO:1000698, selection:METPO:1000699, selection:METPO:1000700, selection:METPO:1000701, selection:METPO:1000702, selection:METPO:1000703, selection:METPO:1000801, selection:METPO:1000802, selection:METPO:1000806, selection:METPO:1000844, selection:METPO:1000870, selection:METPO:1000871, selection:METPO:1000872, selection:METPO:1000881, selection:METPO:1000882, selection:METPO:1003000, selection:METPO:1003021, selection:METPO:1005001, selection:METPO:1005010, selection:METPO:1005011, selection:METPO:1005012, selection:METPO:1005013, selection:METPO:1005014, selection:METPO:1005015, selection:METPO:1005016, selection:METPO:1005017, selection:METPO:1005018, selection:METPO:1005025, selection:METPO:1005026, selection:METPO:1005027, selection:METPO:1005038, selection:METPO:1005039, selection:METPO:1007005, selection:METPO:1007062, selection:METPO:1007070, selection:METPO:1007072, selection:METPO:1007073, selection:METPO:1007074, selection:METPO:1007076, selection:METPO:1007077, selection:METPO:1007080, selection:METPO:1007081, selection:METPO:1007082, selection:METPO:1007083, selection:METPO:1007084, selection:METPO:1007085, selection:METPO:1007086, selection:METPO:1007087, selection:METPO:1007088, selection:METPO:1007089, selection:METPO:1007090, selection:METPO:1007091, selection:METPO:1007092, selection:METPO:2000002, selection:METPO:2000003, selection:METPO:2000004, selection:METPO:2000005, selection:METPO:2000006, selection:METPO:2000007, selection:METPO:2000008, selection:METPO:2000009, selection:METPO:2000010, selection:METPO:2000011, selection:METPO:2000012, selection:METPO:2000013, selection:METPO:2000014, selection:METPO:2000016, selection:METPO:2000017, selection:METPO:2000018, selection:METPO:2000019, selection:METPO:2000049, selection:METPO:2000064, selection:METPO:2000065, selection:METPO:2000200, selection:METPO:2000202, selection:METPO:2000210, selection:METPO:2000302, selection:METPO:2000517, selection:METPO:2000601 | All 22 governed artifacts matched the pinned claw revision. |
| Template decisions and workflow profile validation | passed | True | AssayMech:abts-spectrophotometric-laccase-assay, AssayMech:acc-deaminase-dnph-colorimetric-assay, AssayMech:acetylene-block-n2o-denitrification-assay, AssayMech:adler-capillary-chemotaxis-assay, AssayMech:aerobic-methanotrophy-headspace-gc-assay, AssayMech:ahl-chromobacterium-cv026-biosensor-assay, AssayMech:arginine-dihydrolase-mineral-oil-assay, AssayMech:autoaggregation-spectrophotometric-assay, AssayMech:auxotrophy-minimal-medium-rescue-assay, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:bacteriocin-cfs-agar-well-diffusion-assay, AssayMech:batch-ammonia-oxidation-nitrification-assay, AssayMech:bile-esculin-azide-agar-assay, AssayMech:birchwood-xylan-congo-red-xylanase-assay, AssayMech:candida-serum-germ-tube-assay, AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay, AssayMech:clark-electrode-oxygen-respiration-assay, AssayMech:colloidal-chitin-lugols-chitinase-assay, AssayMech:congo-red-rdar-colony-biofilm-assay, AssayMech:dapi-epifluorescence-total-cell-count-assay, AssayMech:dna-gc-content-hplc-nucleoside-assay, AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay, AssayMech:endospore-germination-od600-kinetics-assay, AssayMech:eps-phenol-sulfuric-microplate-assay, AssayMech:esbl-combination-disk-confirmation-assay, AssayMech:etest-gradient-strip-mic-assay, AssayMech:fame-midi-gc-chemotaxonomy-assay, AssayMech:filter-mating-conjugation-frequency-assay, AssayMech:flow-cytometry-pi-viability-assay, AssayMech:ftir-biotyper-whole-cell-typing-assay, AssayMech:gravimetric-dry-cell-weight-od600-assay, AssayMech:hungate-roll-tube-anaerobic-isolation-assay, AssayMech:hydrocarbon-degradation-2-6-dcpip-assay, AssayMech:hydrogenotrophic-methanogenesis-gc-assay, AssayMech:hypermucoviscosity-string-test-assay, AssayMech:inorganic-sulfur-disproportionation-assay, AssayMech:isothermal-microcalorimetry-tam-growth-assay, AssayMech:l-asparaginase-phenol-red-plate-assay, AssayMech:maldi-tof-blood-culture-identification-assay, AssayMech:mbec-calgary-peg-biofilm-assay, AssayMech:mcim-ecim-carbapenemase-inactivation-assay, AssayMech:natural-competence-transformation-frequency-assay, AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay, AssayMech:novobiocin-disk-susceptibility-assay, AssayMech:o129-vibriostatic-disk-susceptibility-assay, AssayMech:optochin-disk-susceptibility-assay, AssayMech:phage-adsorption-rate-kinetics-assay, AssayMech:phage-one-step-growth-burst-size-assay, AssayMech:phb-crotonic-acid-uv-235nm-assay, AssayMech:pnpp-acid-phosphatase-colorimetric-assay, AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay, AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay, AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay, AssayMech:sodium-phytate-cobalt-chloride-phytase-assay, AssayMech:sole-nitrogen-source-minimal-growth-assay, AssayMech:subsurface-agar-stab-twitching-motility-assay, AssayMech:sulfate-reduction-srb-batch-assay, AssayMech:surface-desiccation-survival-cfu-assay, AssayMech:tellurite-enzymatic-reduction-500nm-assay, AssayMech:tween-80-calcium-opacity-lipase-assay, AssayMech:wet-heat-spore-d-value-inactivation-assay, selection:METPO:1000127, selection:METPO:1000429, selection:METPO:1000430, selection:METPO:1000431, selection:METPO:1000432, selection:METPO:1000531, selection:METPO:1000532, selection:METPO:1000533, selection:METPO:1000601, selection:METPO:1000613, selection:METPO:1000629, selection:METPO:1000631, selection:METPO:1000666, selection:METPO:1000697, selection:METPO:1000698, selection:METPO:1000699, selection:METPO:1000700, selection:METPO:1000701, selection:METPO:1000702, selection:METPO:1000703, selection:METPO:1000801, selection:METPO:1000802, selection:METPO:1000806, selection:METPO:1000844, selection:METPO:1000870, selection:METPO:1000871, selection:METPO:1000872, selection:METPO:1000881, selection:METPO:1000882, selection:METPO:1003000, selection:METPO:1003021, selection:METPO:1005001, selection:METPO:1005010, selection:METPO:1005011, selection:METPO:1005012, selection:METPO:1005013, selection:METPO:1005014, selection:METPO:1005015, selection:METPO:1005016, selection:METPO:1005017, selection:METPO:1005018, selection:METPO:1005025, selection:METPO:1005026, selection:METPO:1005027, selection:METPO:1005038, selection:METPO:1005039, selection:METPO:1007005, selection:METPO:1007062, selection:METPO:1007070, selection:METPO:1007072, selection:METPO:1007073, selection:METPO:1007074, selection:METPO:1007076, selection:METPO:1007077, selection:METPO:1007080, selection:METPO:1007081, selection:METPO:1007082, selection:METPO:1007083, selection:METPO:1007084, selection:METPO:1007085, selection:METPO:1007086, selection:METPO:1007087, selection:METPO:1007088, selection:METPO:1007089, selection:METPO:1007090, selection:METPO:1007091, selection:METPO:1007092, selection:METPO:2000002, selection:METPO:2000003, selection:METPO:2000004, selection:METPO:2000005, selection:METPO:2000006, selection:METPO:2000007, selection:METPO:2000008, selection:METPO:2000009, selection:METPO:2000010, selection:METPO:2000011, selection:METPO:2000012, selection:METPO:2000013, selection:METPO:2000014, selection:METPO:2000016, selection:METPO:2000017, selection:METPO:2000018, selection:METPO:2000019, selection:METPO:2000049, selection:METPO:2000064, selection:METPO:2000065, selection:METPO:2000200, selection:METPO:2000202, selection:METPO:2000210, selection:METPO:2000302, selection:METPO:2000517, selection:METPO:2000601 | Template status=current and inert workflow profile valid. |
| Static catalogue build and integrity verification | passed | True | AssayMech:abts-spectrophotometric-laccase-assay, AssayMech:acc-deaminase-dnph-colorimetric-assay, AssayMech:acetylene-block-n2o-denitrification-assay, AssayMech:adler-capillary-chemotaxis-assay, AssayMech:aerobic-methanotrophy-headspace-gc-assay, AssayMech:ahl-chromobacterium-cv026-biosensor-assay, AssayMech:arginine-dihydrolase-mineral-oil-assay, AssayMech:autoaggregation-spectrophotometric-assay, AssayMech:auxotrophy-minimal-medium-rescue-assay, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:bacteriocin-cfs-agar-well-diffusion-assay, AssayMech:batch-ammonia-oxidation-nitrification-assay, AssayMech:bile-esculin-azide-agar-assay, AssayMech:birchwood-xylan-congo-red-xylanase-assay, AssayMech:candida-serum-germ-tube-assay, AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay, AssayMech:clark-electrode-oxygen-respiration-assay, AssayMech:colloidal-chitin-lugols-chitinase-assay, AssayMech:congo-red-rdar-colony-biofilm-assay, AssayMech:dapi-epifluorescence-total-cell-count-assay, AssayMech:dna-gc-content-hplc-nucleoside-assay, AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay, AssayMech:endospore-germination-od600-kinetics-assay, AssayMech:eps-phenol-sulfuric-microplate-assay, AssayMech:esbl-combination-disk-confirmation-assay, AssayMech:etest-gradient-strip-mic-assay, AssayMech:fame-midi-gc-chemotaxonomy-assay, AssayMech:filter-mating-conjugation-frequency-assay, AssayMech:flow-cytometry-pi-viability-assay, AssayMech:ftir-biotyper-whole-cell-typing-assay, AssayMech:gravimetric-dry-cell-weight-od600-assay, AssayMech:hungate-roll-tube-anaerobic-isolation-assay, AssayMech:hydrocarbon-degradation-2-6-dcpip-assay, AssayMech:hydrogenotrophic-methanogenesis-gc-assay, AssayMech:hypermucoviscosity-string-test-assay, AssayMech:inorganic-sulfur-disproportionation-assay, AssayMech:isothermal-microcalorimetry-tam-growth-assay, AssayMech:l-asparaginase-phenol-red-plate-assay, AssayMech:maldi-tof-blood-culture-identification-assay, AssayMech:mbec-calgary-peg-biofilm-assay, AssayMech:mcim-ecim-carbapenemase-inactivation-assay, AssayMech:natural-competence-transformation-frequency-assay, AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay, AssayMech:novobiocin-disk-susceptibility-assay, AssayMech:o129-vibriostatic-disk-susceptibility-assay, AssayMech:optochin-disk-susceptibility-assay, AssayMech:phage-adsorption-rate-kinetics-assay, AssayMech:phage-one-step-growth-burst-size-assay, AssayMech:phb-crotonic-acid-uv-235nm-assay, AssayMech:pnpp-acid-phosphatase-colorimetric-assay, AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay, AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay, AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay, AssayMech:sodium-phytate-cobalt-chloride-phytase-assay, AssayMech:sole-nitrogen-source-minimal-growth-assay, AssayMech:subsurface-agar-stab-twitching-motility-assay, AssayMech:sulfate-reduction-srb-batch-assay, AssayMech:surface-desiccation-survival-cfu-assay, AssayMech:tellurite-enzymatic-reduction-500nm-assay, AssayMech:tween-80-calcium-opacity-lipase-assay, AssayMech:wet-heat-spore-d-value-inactivation-assay | Built 149 pages for 148 assay records with valid bound file hashes and local links/fragments. |

## Scientific And Domain Assessments

### GC content (METPO:1000127) selection role

grounding: supported. Targets: selection:METPO:1000127.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### GC low (METPO:1000429) selection role

grounding: supported. Targets: selection:METPO:1000429.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### GC mid1 (METPO:1000430) selection role

grounding: supported. Targets: selection:METPO:1000430.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### GC mid2 (METPO:1000431) selection role

grounding: supported. Targets: selection:METPO:1000431.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### GC high (METPO:1000432) selection role

grounding: supported. Targets: selection:METPO:1000432.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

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

### trophic type (METPO:1000631) selection role

grounding: supported. Targets: selection:METPO:1000631.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### cell shape (METPO:1000666) selection role

grounding: supported. Targets: selection:METPO:1000666.

Verified METPO class grounded via MEASURES_PHENOTYPE to 3 operational assay(s) with symmetric seed_ids enforcement.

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

Verified METPO class grounded via MEASURES_PHENOTYPE to 4 operational assay(s) with symmetric seed_ids enforcement.

### motile (METPO:1000702) selection role

grounding: supported. Targets: selection:METPO:1000702.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### non motile (METPO:1000703) selection role

grounding: supported. Targets: selection:METPO:1000703.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations.

### Aerobic respiration (METPO:1000801) selection role

grounding: supported. Targets: selection:METPO:1000801.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### Anaerobic respiration (METPO:1000802) selection role

grounding: supported. Targets: selection:METPO:1000802.

Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s) with symmetric seed_ids enforcement.

### Disproportionation (METPO:1000806) selection role

grounding: supported. Targets: selection:METPO:1000806.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### Methanogenesis (METPO:1000844) selection role

grounding: supported. Targets: selection:METPO:1000844.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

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

Verified METPO class grounded via MEASURES_PHENOTYPE to 3 operational assay(s) with symmetric seed_ids enforcement.

### nitrification (METPO:1005001) selection role

grounding: supported. Targets: selection:METPO:1005001.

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

### denitrification (METPO:1005038) selection role

grounding: supported. Targets: selection:METPO:1005038.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### nitrogen fixation (METPO:1005039) selection role

grounding: supported. Targets: selection:METPO:1005039.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### flagellar arrangement (METPO:1007005) selection role

grounding: supported. Targets: selection:METPO:1007005.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### colony morphology (METPO:1007062) selection role

grounding: supported. Targets: selection:METPO:1007062.

Verified METPO class grounded via MEASURES_PHENOTYPE to 3 operational assay(s) with symmetric seed_ids enforcement.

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

Verified METPO class grounded via MEASURES_PHENOTYPE to 3 operational assay(s) with symmetric seed_ids enforcement.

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

### assimilates (METPO:2000002) selection role

grounding: supported. Targets: selection:METPO:2000002.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational assay(s) with symmetric seed_ids enforcement.

### builds acid from (METPO:2000003) selection role

grounding: supported. Targets: selection:METPO:2000003.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational assay(s) with symmetric seed_ids enforcement.

### builds base from (METPO:2000004) selection role

grounding: supported. Targets: selection:METPO:2000004.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational assay(s) with symmetric seed_ids enforcement.

### builds gas from (METPO:2000005) selection role

grounding: supported. Targets: selection:METPO:2000005.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational assay(s) with symmetric seed_ids enforcement.

### uses as carbon source (METPO:2000006) selection role

grounding: supported. Targets: selection:METPO:2000006.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 3 operational assay(s) with symmetric seed_ids enforcement.

### degrades (METPO:2000007) selection role

grounding: supported. Targets: selection:METPO:2000007.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational assay(s) with symmetric seed_ids enforcement.

### uses as electron acceptor (METPO:2000008) selection role

grounding: supported. Targets: selection:METPO:2000008.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational assay(s) with symmetric seed_ids enforcement.

### uses as electron donor (METPO:2000009) selection role

grounding: supported. Targets: selection:METPO:2000009.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational assay(s) with symmetric seed_ids enforcement.

### uses as energy source (METPO:2000010) selection role

grounding: supported. Targets: selection:METPO:2000010.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational assay(s) with symmetric seed_ids enforcement.

### ferments (METPO:2000011) selection role

grounding: supported. Targets: selection:METPO:2000011.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 6 operational assay(s) with symmetric seed_ids enforcement.

### uses for growth (METPO:2000012) selection role

grounding: supported. Targets: selection:METPO:2000012.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational assay(s) with symmetric seed_ids enforcement.

### hydrolyzes (METPO:2000013) selection role

grounding: supported. Targets: selection:METPO:2000013.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 21 operational assay(s) with symmetric seed_ids enforcement.

### uses as nitrogen source (METPO:2000014) selection role

grounding: supported. Targets: selection:METPO:2000014.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### oxidizes (METPO:2000016) selection role

grounding: supported. Targets: selection:METPO:2000016.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 6 operational assay(s) with symmetric seed_ids enforcement.

### reduces (METPO:2000017) selection role

grounding: supported. Targets: selection:METPO:2000017.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 6 operational assay(s) with symmetric seed_ids enforcement.

### requires for growth (METPO:2000018) selection role

grounding: supported. Targets: selection:METPO:2000018.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### uses for respiration (METPO:2000019) selection role

grounding: supported. Targets: selection:METPO:2000019.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational assay(s) with symmetric seed_ids enforcement.

### uses for anaerobic growth (METPO:2000049) selection role

grounding: supported. Targets: selection:METPO:2000049.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational assay(s) with symmetric seed_ids enforcement.

### tolerates (METPO:2000064) selection role

grounding: supported. Targets: selection:METPO:2000064.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 14 operational assay(s) with symmetric seed_ids enforcement.

### does not tolerate (METPO:2000065) selection role

grounding: supported. Targets: selection:METPO:2000065.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 14 operational assay(s) with symmetric seed_ids enforcement.

### disproportionates (METPO:2000200) selection role

grounding: supported. Targets: selection:METPO:2000200.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### produces (METPO:2000202) selection role

grounding: supported. Targets: selection:METPO:2000202.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 21 operational assay(s) with symmetric seed_ids enforcement.

### accumulates (METPO:2000210) selection role

grounding: supported. Targets: selection:METPO:2000210.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 3 operational assay(s) with symmetric seed_ids enforcement.

### shows activity of (METPO:2000302) selection role

grounding: supported. Targets: selection:METPO:2000302.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 25 operational assay(s) with symmetric seed_ids enforcement.

### grows in (METPO:2000517) selection role

grounding: supported. Targets: selection:METPO:2000517.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 5 operational assay(s) with symmetric seed_ids enforcement.

### denitrifies (METPO:2000601) selection role

grounding: supported. Targets: selection:METPO:2000601.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### ABTS 420 nm spectrophotometric laccase oxidation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:abts-spectrophotometric-laccase-assay.

Independently audited against raw JATS XML (xml:#sec2dot3-polymers-18-02821, xml:#sec2dot4-polymers-18-02821, xml:#sec2dot5-polymers-18-02821, xml:#sec2dot6-polymers-18-02821, xml:#sec2dot8-polymers-18-02821, xml:#sec3dot5-polymers-18-02821, xml:#sec3dot6-polymers-18-02821, xml:#sec3dot7-polymers-18-02821) and pinned METPO (METPO:2000016 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit 'U mL-1'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Dworkin-Foster ACC sole-nitrogen DNPH 540 nm ACC deaminase colorimetric assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:acc-deaminase-dnph-colorimetric-assay.

Independently audited against raw JATS XML (xml:#sec011, xml:#sec012, xml:#sec023, xml:#sec028) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000007 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Acetylene-inhibition (C2H2 block) headspace GC N2O potential denitrification assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:acetylene-block-n2o-denitrification-assay.

Independently audited against raw JATS XML (xml:#sec0004, xml:#sec0006, xml:#sec0007, xml:#sec0008, xml:#sec0010) and pinned METPO (METPO:1005038 (MEASURES_PHENOTYPE), METPO:1000802 (MEASURES_PHENOTYPE), METPO:2000601 (TESTS_PREDICATE), METPO:2000008 (TESTS_PREDICATE)): operational method, measurement readout (unit 'ng g-1 wet sediment h-1'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Modified Adler 1-uL capillary bacterial chemotaxis CFU assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:adler-capillary-chemotaxis-assay.

Independently audited against raw JATS XML (xml:#s1.2, xml:#s3.1, xml:#s3.4, xml:#s3.5, xml:#sm1) and pinned METPO (METPO:1000701 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit 'CFU'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Nitrate mineral salts (NMS) serum-bottle headspace GC-FID methane-oxidation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:aerobic-methanotrophy-headspace-gc-assay.

Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-3, xml:#s3-1) and pinned METPO (METPO:2000016 (TESTS_PREDICATE)): operational method, measurement readout (unit 'nmol·L-1'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Chromobacterium violaceum CV026 parallel-streak AHL quorum-sensing biosensor assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:ahl-chromobacterium-cv026-biosensor-assay.

Independently audited against raw JATS XML (xml:#sec2dot1-pathogens-15-01180, xml:#sec2dot5-pathogens-15-01180, xml:#sec3dot4-pathogens-15-01180) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Mineral-oil-overlaid arginine dihydrolase tube assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:arginine-dihydrolase-mineral-oil-assay.

Independently audited against raw JATS XML (xml:#Sec12, xml:#Sec4, xml:#Sec5) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000004 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Spectrophotometric 2-hour PBS suspension microbial auto-aggregation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:autoaggregation-spectrophotometric-assay.

Independently audited against raw JATS XML (xml:#Sec16, xml:#Sec25, xml:#Sec41, xml:#Sec42, xml:#Sec49) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit '%'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### 96-well M9 minimal-medium nutrient-omission and growth-factor rescue auxotrophy assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:auxotrophy-minimal-medium-rescue-assay.

Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-2, xml:#s2-5, xml:#s3-1, xml:#s3-3, xml:#s4) and pinned METPO (METPO:2000018 (TESTS_PREDICATE), METPO:2000002 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Acetone-methanol extraction reversed-phase HPLC-DAD bacteriochlorophyll and carotenoid assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay.

Independently audited against raw JATS XML (xml:#sec2.1, xml:#sec2.2, xml:#sec2.3, xml:#sec4.1, xml:#sec4.2, xml:#sec4.3) and pinned METPO (METPO:1003021 (MEASURES_PHENOTYPE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit 'molecules per cell'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### pH-neutralized, heat- and catalase-treated CFS agar well-diffusion bacteriocin screening assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:bacteriocin-cfs-agar-well-diffusion-assay.

Independently audited against raw JATS XML (xml:#Sec18, xml:#Sec21, xml:#Sec27, xml:#Sec45, xml:#Sec5) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mm'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Batch freshwater-medium Griess/indophenol ammonia-oxidation (nitrification) kinetic assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:batch-ammonia-oxidation-nitrification-assay.

Independently audited against raw JATS XML (xml:#sec2-1, xml:#sec2-3, xml:#sec2-4, xml:#sec2-5, xml:#sec2-8, xml:#sec3-1, xml:#sec3-2, xml:#sec4) and pinned METPO (METPO:1005001 (MEASURES_PHENOTYPE), METPO:1000631 (MEASURES_PHENOTYPE), METPO:2000016 (TESTS_PREDICATE), METPO:2000009 (TESTS_PREDICATE), METPO:2000010 (TESTS_PREDICATE)): operational method, measurement readout (unit 'fmol NO2- cell-1 h-1'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Bile Esculin Azide (BEA) selective-differential agar assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:bile-esculin-azide-agar-assay.

Independently audited against raw JATS XML (xml:#sec2dot2-foods-15-03112, xml:#sec2dot5-foods-15-03112, xml:#sec3dot1-foods-15-03112, xml:#sec3dot7-foods-15-03112) and pinned METPO (METPO:2000013 (TESTS_PREDICATE)): operational method, measurement readout (unit 'log10 CFU/g'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Birchwood xylan Congo-red agar xylanase clearance plate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:birchwood-xylan-congo-red-xylanase-assay.

Independently audited against raw JATS XML (xml:#Sec19, xml:#Sec4) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000007 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mm'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Fetal bovine serum Candida germ tube microscopy assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:candida-serum-germ-tube-assay.

Independently audited against raw JATS XML (xml:#sec2-2, xml:#sec4-1, xml:#sec4-4) and pinned METPO (METPO:1000666 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit '%'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Ion-chromatography sulfate production and acidification chemolithotrophic sulfur-oxidation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay.

Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-2, xml:#s2-7, xml:#s3-1, xml:#s3-3) and pinned METPO (METPO:2000016 (TESTS_PREDICATE), METPO:2000009 (TESTS_PREDICATE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mM'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Hansatech Clark-type polarographic oxygraph microbial oxygen-respiration assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:clark-electrode-oxygen-respiration-assay.

Independently audited against raw JATS XML (xml:#feb270414-sec-0011, xml:#feb270414-sec-0012, xml:#feb270414-sec-0019) and pinned METPO (METPO:1000801 (MEASURES_PHENOTYPE), METPO:2000019 (TESTS_PREDICATE), METPO:2000009 (TESTS_PREDICATE)): operational method, measurement readout (unit 'nmol O2 min-1 mg-1'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Colloidal chitin agar Lugol's iodine chitinase hydrolysis plate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:colloidal-chitin-lugols-chitinase-assay.

Independently audited against raw JATS XML (xml:#sec19, xml:#sec24, xml:#sec38) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000007 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Salt-free Congo red and Coomassie blue rdar colony biofilm morphotype assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:congo-red-rdar-colony-biofilm-assay.

Independently audited against raw JATS XML (xml:#Sec11, xml:#Sec3, xml:#Sec5, xml:#Sec7) and pinned METPO (METPO:1007077 (MEASURES_PHENOTYPE), METPO:1007062 (MEASURES_PHENOTYPE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Formaldehyde-fixed 0.2 um polycarbonate filter DAPI epifluorescence microbial count assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:dapi-epifluorescence-total-cell-count-assay.

Independently audited against raw JATS XML (xml:#sec18, xml:#sec3, xml:#sec4) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'bacteria per cell'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Nuclease P1 digestion reversed-phase HPLC-UV (270 nm) genomic DNA G+C content assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:dna-gc-content-hplc-nucleoside-assay.

Independently audited against raw JATS XML (xml:#s2-2, xml:#s3-1, xml:#s3-3) and pinned METPO (METPO:1000127 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit 'mol%'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### McClung-Toabe egg yolk agar lecithinase plate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay.

Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-3, xml:#s3-2) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### 96-well microplate heat-activated endospore L-alanine germination OD600 reduction kinetics assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:endospore-germination-od600-kinetics-assay.

Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-3, xml:#s2-4, xml:#s4-1, xml:#s4-2, xml:#s4-3) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit '%'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Ethanol-precipitated exopolysaccharide (EPS) phenol-sulfuric acid 490 nm microplate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:eps-phenol-sulfuric-microplate-assay.

Independently audited against raw JATS XML (xml:#s2-3, xml:#s4-1, xml:#s4-6, xml:#s4-8) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### CLSI cephalosporin-clavulanate combination disk ESBL confirmation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:esbl-combination-disk-confirmation-assay.

Independently audited against raw JATS XML (xml:#sec008, xml:#sec019, xml:#sec021, xml:#sec022) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mm'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### ETEST antimicrobial gradient-diffusion strip MIC assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:etest-gradient-strip-mic-assay.

Independently audited against raw JATS XML (xml:#dkae271-s2.1, xml:#dkae271-s2.2, xml:#dkae271-s2.3, xml:#dkae271-s3.2.1, xml:#dkae271-s3.2.2, xml:#dkae271-s3.3.1, xml:#dkae271-s3.3.2, xml:#dkae271-s4) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mg/L'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### MIDI Sherlock cellular fatty acid methyl ester (FAME) GC chemotaxonomy assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:fame-midi-gc-chemotaxonomy-assay.

Independently audited against raw JATS XML (xml:#s2b, xml:#s3d, xml:#s4a, xml:#s4d) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit '%'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### 0.22-um membrane filter-mating bacterial plasmid conjugation frequency assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:filter-mating-conjugation-frequency-assay.

Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-4, xml:#s3-4) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Propidium iodide (35 uM) single-dye flow cytometry microbial membrane-integrity viability assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:flow-cytometry-pi-viability-assay.

Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-4, xml:#s4-1, xml:#s4-4, xml:#s4-6) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit '%'), 3 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Bruker IR Biotyper transmission FTIR whole-cell bacterial strain-typing assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:ftir-biotyper-whole-cell-typing-assay.

Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-2, xml:#s2-3, xml:#s3-1, xml:#s3-2, xml:#s3-3-3, xml:#s3-3-5) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Oven-dried gravimetric dry cell weight (DCW) and OD600 biomass calibration assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:gravimetric-dry-cell-weight-od600-assay.

Independently audited against raw JATS XML (xml:#sec0008, xml:#sec0010, xml:#sec0014, xml:#sec0020) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'g DCW/L per OD600 unit'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Hungate roll-tube strict-anaerobic colony isolation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:hungate-roll-tube-anaerobic-isolation-assay.

Independently audited against raw JATS XML (xml:#sec002, xml:#sec003) and pinned METPO (METPO:2000049 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Bushnell-Haas 2,6-DCPIP 609 nm redox-indicator hydrocarbon-degradation screening assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:hydrocarbon-degradation-2-6-dcpip-assay.

Independently audited against raw JATS XML (xml:#S2.SS1.SSS1, xml:#S2.SS2.SSS1, xml:#S3.SS2, xml:#S4) and pinned METPO (METPO:2000007 (TESTS_PREDICATE), METPO:2000016 (TESTS_PREDICATE)): operational method, measurement readout (unit '%'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Headspace GC-TCD hydrogenotrophic methanogenesis (CH4 production rate) serum-bottle assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:hydrogenotrophic-methanogenesis-gc-assay.

Independently audited against raw JATS XML (xml:#gch270035-sec-0030, xml:#gch270035-sec-0040, xml:#gch270035-sec-0050, xml:#gch270035-sec-0130, xml:#gch270035-sec-0140, xml:#gch270035-sec-0150) and pinned METPO (METPO:1000844 (MEASURES_PHENOTYPE), METPO:2000202 (TESTS_PREDICATE), METPO:2000009 (TESTS_PREDICATE), METPO:2000010 (TESTS_PREDICATE)): operational method, measurement readout (unit 'me-eq/d'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Colony loop-stretch hypermucoviscosity string test assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:hypermucoviscosity-string-test-assay.

Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-4, xml:#s3-1, xml:#s3-3) and pinned METPO (METPO:1007062 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Anaerobic ferrihydrite-scavenged ion-chromatography and ferrozine inorganic sulfur disproportionation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:inorganic-sulfur-disproportionation-assay.

Independently audited against raw JATS XML (xml:#sec2dot1-microorganisms-14-01916, xml:#sec2dot2-microorganisms-14-01916, xml:#sec3dot2-microorganisms-14-01916) and pinned METPO (METPO:1000806 (MEASURES_PHENOTYPE), METPO:2000200 (TESTS_PREDICATE), METPO:2000049 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mM'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### TAM III 48-channel isothermal batch microcalorimetry microbial growth and susceptibility assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:isothermal-microcalorimetry-tam-growth-assay.

Independently audited against raw JATS XML (xml:#sec2dot3-jof-05-00103, xml:#sec2dot4-jof-05-00103, xml:#sec2dot5-jof-05-00103, xml:#sec3dot1-jof-05-00103, xml:#sec3dot3-jof-05-00103, xml:#sec3dot4-jof-05-00103) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit 'uW'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Phenol-red Czapek-Dox L-asparaginase agar plate screening assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:l-asparaginase-phenol-red-plate-assay.

Independently audited against raw JATS XML (xml:#Sec10, xml:#Sec13, xml:#Sec20) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000004 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Direct-from-blood-culture MALDI-TOF MS microbial protein-fingerprint identification assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:maldi-tof-blood-culture-identification-assay.

Independently audited against raw JATS XML (xml:#s2a, xml:#s2b1, xml:#s2b2, xml:#s2c, xml:#s2d, xml:#s3a, xml:#s3b, xml:#s3c, xml:#s4) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Calgary Biofilm Device (96-peg lid) Minimum Biofilm Eradication Concentration (MBEC) assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:mbec-calgary-peg-biofilm-assay.

Independently audited against raw JATS XML (xml:#s2e, xml:#s2g, xml:#s4a, xml:#s4c, xml:#s4f, xml:#s4g) and pinned METPO (METPO:1007077 (MEASURES_PHENOTYPE), METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Modified and EDTA-modified carbapenem inactivation method (mCIM/eCIM) assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:mcim-ecim-carbapenemase-inactivation-assay.

Independently audited against raw JATS XML (xml:#Sec10, xml:#Sec11, xml:#Sec3, xml:#Sec7) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000013 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Inducible-competence genomic-DNA natural transformation frequency CFU assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:natural-competence-transformation-frequency-assay.

Independently audited against raw JATS XML (xml:#s2c, xml:#s2d, xml:#s2e, xml:#s3a, xml:#s3b, xml:#s3h) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Cell-free nitrocefin 490 nm recombinant AmpC beta-lactamase inhibition kinetic assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay.

Independently audited against raw JATS XML (xml:#sec2.4, xml:#sec2.7, xml:#sec2.8, xml:#sec4.13, xml:#sec4.14) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'uM'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### 5 ug novobiocin disk diffusion susceptibility assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:novobiocin-disk-susceptibility-assay.

Independently audited against raw JATS XML (xml:#s2a, xml:#s2b, xml:#s3a) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mm'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Vibriostatic agent O/129 (10 ug and 150 ug) susceptibility assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:o129-vibriostatic-disk-susceptibility-assay.

Independently audited against raw JATS XML (xml:#s2, xml:#s3) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Optochin disk susceptibility blood-agar identification assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:optochin-disk-susceptibility-assay.

Independently audited against raw JATS XML (xml:#Sec16, xml:#Sec17, xml:#Sec5, xml:#Sec6) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mm'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Chloramphenicol-arrested bacteriophage adsorption rate constant (k) and endpoint kinetics assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:phage-adsorption-rate-kinetics-assay.

Independently audited against raw JATS XML (xml:#s2-10, xml:#s2-11, xml:#s2-12, xml:#s3-3, xml:#s3-4, xml:#s4) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'mL/min'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Bacteriophage one-step growth curve latent-period and burst-size plaque assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:phage-one-step-growth-burst-size-assay.

Independently audited against raw JATS XML (xml:#s2b1, xml:#s2b2, xml:#s3) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'phages per cell'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Sodium-hypochlorite extraction crotonic acid 235 nm UV polyhydroxybutyrate (PHB) assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:phb-crotonic-acid-uv-235nm-assay.

Independently audited against raw JATS XML (xml:#Sec10, xml:#Sec13, xml:#Sec16, xml:#Sec5) and pinned METPO (METPO:2000210 (TESTS_PREDICATE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mg/ml'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### p-Nitrophenyl phosphate (pNPP) 405 nm acid phosphatase colorimetric assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:pnpp-acid-phosphatase-colorimetric-assay.

Independently audited against raw JATS XML (xml:#sec2.4, xml:#sec2.6, xml:#sec2.7.2, xml:#sec2.7.3, xml:#sec2.8, xml:#sec3.2, xml:#sec3.3, xml:#sec3.3.3) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit 'U/mL'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Chloroform and 0.2 N HCl pyocyanin 520 nm spectrophotometric extraction assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay.

Independently audited against raw JATS XML (xml:#s2c, xml:#s3a, xml:#s3q) and pinned METPO (METPO:1003021 (MEASURES_PHENOTYPE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Reversed-phase HPLC-DAD (275 nm) respiratory quinone chemotaxonomy assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay.

Independently audited against raw JATS XML (xml:#S4.SS2, xml:#S6, xml:#S7.SS3) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Simulated gastric fluid (pH 2.5 pepsin) and intestinal fluid (3% ox-gall pancreatin) CFU survival assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay.

Independently audited against raw JATS XML (xml:#FPar1, xml:#Sec9) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'log10 CFU/mL'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Modified Chalmers sodium-phytate cobalt-chloride counterstain phytase plate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:sodium-phytate-cobalt-chloride-phytase-assay.

Independently audited against raw JATS XML (xml:#fsn31229-sec-0003, xml:#fsn31229-sec-0011, xml:#fsn31229-sec-0012, xml:#fsn31229-sec-0019, xml:#fsn31229-sec-0020) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mm'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Defined minimal-medium OD600 sole-nitrogen-source utilization growth-rate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:sole-nitrogen-source-minimal-growth-assay.

Independently audited against raw JATS XML (xml:#Sec14, xml:#Sec15, xml:#Sec3, xml:#Sec4) and pinned METPO (METPO:2000014 (TESTS_PREDICATE), METPO:2000002 (TESTS_PREDICATE), METPO:2000012 (TESTS_PREDICATE)): operational method, measurement readout (unit 'h-1'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Subsurface 1% LB agar-plastic stab crystal-violet twitching motility assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:subsurface-agar-stab-twitching-motility-assay.

Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-3, xml:#s2-4, xml:#s2-5, xml:#s3, xml:#s4-1, xml:#s4-5) and pinned METPO (METPO:1000701 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit '%'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Anaerobic batch turbidimetric-sulfate and methylene-blue-sulfide sulfate-reduction (SRB) assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:sulfate-reduction-srb-batch-assay.

Independently audited against raw JATS XML (xml:#Sec11, xml:#Sec12, xml:#Sec13, xml:#Sec14, xml:#Sec4, xml:#Sec6, xml:#Sec8, xml:#Sec9) and pinned METPO (METPO:1000802 (MEASURES_PHENOTYPE), METPO:2000017 (TESTS_PREDICATE), METPO:2000008 (TESTS_PREDICATE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mg SO4^2-·g TVS^-1·day^-1'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Controlled 31% RH glass-coverslip long-term bacterial desiccation survival CFU assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:surface-desiccation-survival-cfu-assay.

Independently audited against raw JATS XML (xml:#s2b, xml:#s2l, xml:#s3h) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'CFU per coverslip'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Cell-free extract NADH/NADPH-dependent potassium tellurite (K2TeO3) 500 nm reduction assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:tellurite-enzymatic-reduction-500nm-assay.

Independently audited against raw JATS XML (xml:#Sec11, xml:#Sec12, xml:#Sec13, xml:#Sec14, xml:#Sec4, xml:#Sec5, xml:#Sec9) and pinned METPO (METPO:2000017 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit 'U'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Tween 80 calcium-chloride agar opacity lipase/esterase assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:tween-80-calcium-opacity-lipase-assay.

Independently audited against raw JATS XML (xml:#Sec20, xml:#Sec21, xml:#Sec25, xml:#Sec28, xml:#Sec3, xml:#Sec7) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit '%'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Thermostatic water-bath thermal-death-tube wet-heat spore D-value and z-value inactivation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:wet-heat-spore-d-value-inactivation-assay.

Independently audited against raw JATS XML (xml:#sec2.1, xml:#sec2.2, xml:#sec2.3, xml:#sec2.4, xml:#sec2.5, xml:#sec2.6, xml:#sec3.1, xml:#sec3.2, xml:#sec3.3) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'min'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Wave 2 source digests, licenses, AST polarity corrections, and append-only history

provenance: supported. Targets: AssayMech:abts-spectrophotometric-laccase-assay, AssayMech:acc-deaminase-dnph-colorimetric-assay, AssayMech:acetylene-block-n2o-denitrification-assay, AssayMech:adler-capillary-chemotaxis-assay, AssayMech:aerobic-methanotrophy-headspace-gc-assay, AssayMech:ahl-chromobacterium-cv026-biosensor-assay, AssayMech:arginine-dihydrolase-mineral-oil-assay, AssayMech:autoaggregation-spectrophotometric-assay, AssayMech:auxotrophy-minimal-medium-rescue-assay, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:bacteriocin-cfs-agar-well-diffusion-assay, AssayMech:batch-ammonia-oxidation-nitrification-assay, AssayMech:bile-esculin-azide-agar-assay, AssayMech:birchwood-xylan-congo-red-xylanase-assay, AssayMech:candida-serum-germ-tube-assay, AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay, AssayMech:clark-electrode-oxygen-respiration-assay, AssayMech:colloidal-chitin-lugols-chitinase-assay, AssayMech:congo-red-rdar-colony-biofilm-assay, AssayMech:dapi-epifluorescence-total-cell-count-assay, AssayMech:dna-gc-content-hplc-nucleoside-assay, AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay, AssayMech:endospore-germination-od600-kinetics-assay, AssayMech:eps-phenol-sulfuric-microplate-assay, AssayMech:esbl-combination-disk-confirmation-assay, AssayMech:etest-gradient-strip-mic-assay, AssayMech:fame-midi-gc-chemotaxonomy-assay, AssayMech:filter-mating-conjugation-frequency-assay, AssayMech:flow-cytometry-pi-viability-assay, AssayMech:ftir-biotyper-whole-cell-typing-assay, AssayMech:gravimetric-dry-cell-weight-od600-assay, AssayMech:hungate-roll-tube-anaerobic-isolation-assay, AssayMech:hydrocarbon-degradation-2-6-dcpip-assay, AssayMech:hydrogenotrophic-methanogenesis-gc-assay, AssayMech:hypermucoviscosity-string-test-assay, AssayMech:inorganic-sulfur-disproportionation-assay, AssayMech:isothermal-microcalorimetry-tam-growth-assay, AssayMech:l-asparaginase-phenol-red-plate-assay, AssayMech:maldi-tof-blood-culture-identification-assay, AssayMech:mbec-calgary-peg-biofilm-assay, AssayMech:mcim-ecim-carbapenemase-inactivation-assay, AssayMech:natural-competence-transformation-frequency-assay, AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay, AssayMech:novobiocin-disk-susceptibility-assay, AssayMech:o129-vibriostatic-disk-susceptibility-assay, AssayMech:optochin-disk-susceptibility-assay, AssayMech:phage-adsorption-rate-kinetics-assay, AssayMech:phage-one-step-growth-burst-size-assay, AssayMech:phb-crotonic-acid-uv-235nm-assay, AssayMech:pnpp-acid-phosphatase-colorimetric-assay, AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay, AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay, AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay, AssayMech:sodium-phytate-cobalt-chloride-phytase-assay, AssayMech:sole-nitrogen-source-minimal-growth-assay, AssayMech:subsurface-agar-stab-twitching-motility-assay, AssayMech:sulfate-reduction-srb-batch-assay, AssayMech:surface-desiccation-survival-cfu-assay, AssayMech:tellurite-enzymatic-reduction-500nm-assay, AssayMech:tween-80-calcium-opacity-lipase-assay, AssayMech:wet-heat-spore-d-value-inactivation-assay.

All 60 new Wave 2 source projections match exact catalogue SHA-256 digests and raw XML &lt;permissions&gt;; all 7 AST METPO:2000064/2000065 polarity inversions, 8 METPO overclaims, and 24 verbatim XML/locator issues were remediated through 54 append-only assaymech new-history EDIT transactions and independently re-verified.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries

- retain: AssayMech:esbl-combination-disk-confirmation-assay, AssayMech:etest-gradient-strip-mic-assay, AssayMech:mcim-ecim-carbapenemase-inactivation-assay, AssayMech:mbec-calgary-peg-biofilm-assay, AssayMech:novobiocin-disk-susceptibility-assay, AssayMech:o129-vibriostatic-disk-susceptibility-assay, AssayMech:optochin-disk-susceptibility-assay. Distinct antimicrobial susceptibility and phenotypic resistance mechanisms (ESBL clavulanate synergy, continuous gradient Etest strip MIC, mCIM/eCIM carbapenemase inactivation, Calgary peg MBEC biofilm eradication, and taxonomic diagnostic disks for novobiocin, vibriostatic O/129, and optochin), all normalized to accurate METPO:2000064 (tolerates = resistance) / METPO:2000065 (does not tolerate = susceptibility) polarity.
- retain: AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay, AssayMech:hypermucoviscosity-string-test-assay. Retained with narrowed operational scope and explicit metpo research gaps after removing unsupported METPO groundings (cell-free recombinant AmpC nitrocefin inhibitor assay has no whole-cell tolerance METPO class; hypermucoviscosity string test measures colony viscosity/stretch rather than capsule microscopy presence).
- retain: AssayMech:aerobic-methanotrophy-headspace-gc-assay, AssayMech:hydrogenotrophic-methanogenesis-gc-assay, AssayMech:sulfate-reduction-srb-batch-assay, AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay, AssayMech:inorganic-sulfur-disproportionation-assay, AssayMech:batch-ammonia-oxidation-nitrification-assay, AssayMech:acetylene-block-n2o-denitrification-assay. Non-overlapping biogeochemical redox and gas-metabolism assays spanning CH4 oxidation, H2/CO2 methanogenesis, sulfate reduction, thiosulfate/sulfur oxidation, inorganic sulfur disproportionation, nitrification, and acetylene-block N2O denitrification, each narrowed to strictly measured chemical/gas endpoints.
- retain: AssayMech:fame-midi-gc-chemotaxonomy-assay, AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay, AssayMech:dna-gc-content-hplc-nucleoside-assay, AssayMech:maldi-tof-blood-culture-identification-assay, AssayMech:ftir-biotyper-whole-cell-typing-assay. Distinct analytical chemotaxonomy and biophysical typing modalities: GC fatty-acid methyl esters, HPLC respiratory quinone profiling, HPLC nucleoside DNA G+C mol%, MALDI-TOF ribosomal protein MS, and FTIR whole-cell vibrational spectroscopy.
- retain: AssayMech:phage-adsorption-rate-kinetics-assay, AssayMech:phage-one-step-growth-burst-size-assay, AssayMech:filter-mating-conjugation-frequency-assay, AssayMech:natural-competence-transformation-frequency-assay. Distinct phage lifecycle and horizontal gene transfer endpoints: reversible/irreversible phage adsorption rate constant k, one-step latent period and burst size, cell-contact plasmid conjugation frequency, and cell-free DNA natural transformation frequency.

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| src-agrawal-2014-pmc4327755 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4327755/; PMCID PMC4327755; DOI 10.1007/s13205-014-0198-9; projection curation/sources/agrawal-2014-pmc4327755.json | supports | Independently audited raw PMC JATS XML (PMC4327755, 197614 bytes, license CC-BY-2.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/agrawal-2014-pmc4327755.json. |
| src-aja-macaya-2026-pmc13556242 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13556242/; PMCID PMC13556242; DOI 10.1128/jcm.00340-26; projection curation/sources/aja-macaya-2026-pmc13556242.json | supports | Independently audited raw PMC JATS XML (PMC13556242, 130002 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/aja-macaya-2026-pmc13556242.json. |
| src-allard-massicotte-2016-pmc5137498 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5137498/; PMCID PMC5137498; DOI 10.1128/mBio.01664-16; projection curation/sources/allard-massicotte-2016-pmc5137498.json | supports | Independently audited raw PMC JATS XML (PMC5137498, 146789 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/allard-massicotte-2016-pmc5137498.json. |
| src-antunes-2011-pmc3148234 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3148234/; PMCID PMC3148234; DOI 10.1371/journal.pone.0022674; projection curation/sources/antunes-2011-pmc3148234.json | supports | Independently audited raw PMC JATS XML (PMC3148234, 109348 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/antunes-2011-pmc3148234.json. |
| src-asare-2026-pmc13780331 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13780331/; PMCID PMC13780331; DOI 10.1128/aem.00824-26; projection curation/sources/asare-2026-pmc13780331.json | supports | Independently audited raw PMC JATS XML (PMC13780331, 146171 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/asare-2026-pmc13780331.json. |
| src-barnshaw-2025-pmc12607626 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12607626/; PMCID PMC12607626; DOI 10.1128/mbio.02521-25; projection curation/sources/barnshaw-2025-pmc12607626.json | supports | Independently audited raw PMC JATS XML (PMC12607626, 208513 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/barnshaw-2025-pmc12607626.json. |
| src-butarelli-2026-pmc12911358 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12911358/; PMCID PMC12911358; DOI 10.1128/msystems.01311-25; projection curation/sources/butarelli-2026-pmc12911358.json | supports | Independently audited raw PMC JATS XML (PMC12911358, 170449 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/butarelli-2026-pmc12911358.json. |
| src-chen-2023-pmc10443036 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/; PMCID PMC10443036; DOI 10.1021/acssynbio.3c00237; projection curation/sources/chen-2023-pmc10443036.json | supports | Independently audited raw PMC JATS XML (PMC10443036, 96937 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/chen-2023-pmc10443036.json. |
| src-chhibber-2013-pmc3572146 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3572146/; PMCID PMC3572146; DOI 10.1371/journal.pone.0056022; projection curation/sources/chhibber-2013-pmc3572146.json | supports | Independently audited raw PMC JATS XML (PMC3572146, 110178 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/chhibber-2013-pmc3572146.json. |
| src-chung-2021-pmc8600724 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8600724/; PMCID PMC8600724; DOI 10.1186/s12864-021-08162-4; projection curation/sources/chung-2021-pmc8600724.json | supports | Independently audited raw PMC JATS XML (PMC8600724, 196104 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/chung-2021-pmc8600724.json. |
| src-cui-2026-pmc13609358 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13609358/; PMCID PMC13609358; DOI 10.3390/microorganisms14091916; projection curation/sources/cui-2026-pmc13609358.json | supports | Independently audited raw PMC JATS XML (PMC13609358, 155393 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/cui-2026-pmc13609358.json. |
| src-de-almeida-afonso-2025-pmc12290674 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12290674/; PMCID PMC12290674; DOI 10.1021/acsomega.4c10512; projection curation/sources/de-almeida-afonso-2025-pmc12290674.json | supports | Independently audited raw PMC JATS XML (PMC12290674, 106800 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/de-almeida-afonso-2025-pmc12290674.json. |
| src-deng-2025-pmc12502750 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12502750/; PMCID PMC12502750; DOI 10.1128/spectrum.02117-25; projection curation/sources/deng-2025-pmc12502750.json | supports | Independently audited raw PMC JATS XML (PMC12502750, 103589 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/deng-2025-pmc12502750.json. |
| src-di-luca-2019-pmc6958376 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6958376/; PMCID PMC6958376; DOI 10.3390/jof5040103; projection curation/sources/di-luca-2019-pmc6958376.json | supports | Independently audited raw PMC JATS XML (PMC6958376, 128808 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/di-luca-2019-pmc6958376.json. |
| src-dieltjens-2020-pmc6952394 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6952394/; PMCID PMC6952394; DOI 10.1038/s41467-019-13660-x; projection curation/sources/dieltjens-2020-pmc6952394.json | supports | Independently audited raw PMC JATS XML (PMC6952394, 155326 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/dieltjens-2020-pmc6952394.json. |
| src-emerson-2007-pmc1930151 | https://pmc.ncbi.nlm.nih.gov/articles/PMC1930151/; PMCID PMC1930151; DOI 10.1371/journal.pone.0000667; projection curation/sources/emerson-2007-pmc1930151.json | supports | Independently audited raw PMC JATS XML (PMC1930151, 104764 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/emerson-2007-pmc1930151.json. |
| src-evelyn-2021-pmc8221884 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8221884/; PMCID PMC8221884; DOI 10.1155/2021/5594362; projection curation/sources/evelyn-2021-pmc8221884.json | supports | Independently audited raw PMC JATS XML (PMC8221884, 74705 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/evelyn-2021-pmc8221884.json. |
| src-gao-2026-pmc13556211 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13556211/; PMCID PMC13556211; DOI 10.1128/mbio.01316-26; projection curation/sources/gao-2026-pmc13556211.json | supports | Independently audited raw PMC JATS XML (PMC13556211, 121460 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/gao-2026-pmc13556211.json. |
| src-garcia-2026-pmc13040789 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13040789/; PMCID PMC13040789; DOI 10.3389/fmicb.2026.1782430; projection curation/sources/garcia-2026-pmc13040789.json | supports | Independently audited raw PMC JATS XML (PMC13040789, 158321 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/garcia-2026-pmc13040789.json. |
| src-halo-2026-pmc13754142 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13754142/; PMCID PMC13754142; DOI 10.1371/journal.pone.0360553; projection curation/sources/halo-2026-pmc13754142.json | supports | Independently audited raw PMC JATS XML (PMC13754142, 184746 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/halo-2026-pmc13754142.json. |
| src-huynh-2015-pmc4382158 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4382158/; PMCID PMC4382158; DOI 10.1371/journal.pone.0121565; projection curation/sources/huynh-2015-pmc4382158.json | supports | Independently audited raw PMC JATS XML (PMC4382158, 68239 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/huynh-2015-pmc4382158.json. |
| src-la-scola-2009-pmc2777307 | https://pmc.ncbi.nlm.nih.gov/articles/PMC2777307/; PMCID PMC2777307; DOI 10.1371/journal.pone.0008041; projection curation/sources/la-scola-2009-pmc2777307.json | supports | Independently audited raw PMC JATS XML (PMC2777307, 95921 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/la-scola-2009-pmc2777307.json. |
| src-larkin-2017-pmc5404565 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5404565/; PMCID PMC5404565; DOI 10.1128/AAC.02396-16; projection curation/sources/larkin-2017-pmc5404565.json | supports | Independently audited raw PMC JATS XML (PMC5404565, 151393 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/larkin-2017-pmc5404565.json. |
| src-lehtovirta-morley-2016-pmc4830249 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4830249/; PMCID PMC4830249; DOI 10.1093/femsec/fiw057; projection curation/sources/lehtovirta-morley-2016-pmc4830249.json | supports | Independently audited raw PMC JATS XML (PMC4830249, 103987 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/lehtovirta-morley-2016-pmc4830249.json. |
| src-lin-2026-pmc13196923 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13196923/; PMCID PMC13196923; DOI 10.1371/journal.pone.0350088; projection curation/sources/lin-2026-pmc13196923.json | supports | Independently audited raw PMC JATS XML (PMC13196923, 121107 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/lin-2026-pmc13196923.json. |
| src-lo-scrudato-2012-pmc3380833 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3380833/; PMCID PMC3380833; DOI 10.1371/journal.pgen.1002778; projection curation/sources/lo-scrudato-2012-pmc3380833.json | supports | Independently audited raw PMC JATS XML (PMC3380833, 197623 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/lo-scrudato-2012-pmc3380833.json. |
| src-mahfouz-2026-pmc13451190 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13451190/; PMCID PMC13451190; DOI 10.1038/s41598-026-64238-9; projection curation/sources/mahfouz-2026-pmc13451190.json | supports | Independently audited raw PMC JATS XML (PMC13451190, 165829 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/mahfouz-2026-pmc13451190.json. |
| src-mailhot-2026-pmc13523501 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13523501/; PMCID PMC13523501; DOI 10.1021/acscentsci.6c00396; projection curation/sources/mailhot-2026-pmc13523501.json | supports | Independently audited raw PMC JATS XML (PMC13523501, 167449 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/mailhot-2026-pmc13523501.json. |
| src-martins-2026-pmc13824110 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13824110/; PMCID PMC13824110; DOI 10.1007/s42770-026-02153-x; projection curation/sources/martins-2026-pmc13824110.json | supports | Independently audited raw PMC JATS XML (PMC13824110, 113702 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/martins-2026-pmc13824110.json. |
| src-massip-2024-pmc11441990 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11441990/; PMCID PMC11441990; DOI 10.1093/jac/dkae271; projection curation/sources/massip-2024-pmc11441990.json | supports | Independently audited raw PMC JATS XML (PMC11441990, 101916 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/massip-2024-pmc11441990.json. |
| src-mohammadikouchesfahani-2019-pmc6848837 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6848837/; PMCID PMC6848837; DOI 10.1002/fsn3.1229; projection curation/sources/mohammadikouchesfahani-2019-pmc6848837.json | supports | Independently audited raw PMC JATS XML (PMC6848837, 111304 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/mohammadikouchesfahani-2019-pmc6848837.json. |
| src-molale-tom-2024-pmc10845987 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10845987/; PMCID PMC10845987; DOI 10.1128/spectrum.03359-23; projection curation/sources/molale-tom-2024-pmc10845987.json | supports | Independently audited raw PMC JATS XML (PMC10845987, 163485 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/molale-tom-2024-pmc10845987.json. |
| src-mulcahy-2008-pmc2581603 | https://pmc.ncbi.nlm.nih.gov/articles/PMC2581603/; PMCID PMC2581603; DOI 10.1371/journal.ppat.1000213; projection curation/sources/mulcahy-2008-pmc2581603.json | supports | Independently audited raw PMC JATS XML (PMC2581603, 154691 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/mulcahy-2008-pmc2581603.json. |
| src-natale-2026-pmc13830476 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13830476/; PMCID PMC13830476; DOI 10.1007/s00449-026-03440-5; projection curation/sources/natale-2026-pmc13830476.json | supports | Independently audited raw PMC JATS XML (PMC13830476, 100708 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/natale-2026-pmc13830476.json. |
| src-noe-2026-pmc13055311 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13055311/; PMCID PMC13055311; DOI 10.1128/spectrum.02492-25; projection curation/sources/noe-2026-pmc13055311.json | supports | Independently audited raw PMC JATS XML (PMC13055311, 127373 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/noe-2026-pmc13055311.json. |
| src-nong-2026-pmc13846085 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13846085/; PMCID PMC13846085; DOI 10.1186/s13036-026-00769-z; projection curation/sources/nong-2026-pmc13846085.json | supports | Independently audited raw PMC JATS XML (PMC13846085, 162923 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/nong-2026-pmc13846085.json. |
| src-ohyama-2026-pmc13689481 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13689481/; PMCID PMC13689481; DOI 10.1128/spectrum.01838-26; projection curation/sources/ohyama-2026-pmc13689481.json | supports | Independently audited raw PMC JATS XML (PMC13689481, 115194 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/ohyama-2026-pmc13689481.json. |
| src-okada-2026-pmc12959844 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12959844/; PMCID PMC12959844; DOI 10.1099/ijsem.0.007016; projection curation/sources/okada-2026-pmc12959844.json | supports | Independently audited raw PMC JATS XML (PMC12959844, 102277 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/okada-2026-pmc12959844.json. |
| src-orizola-2020-pmc7260758 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7260758/; PMCID PMC7260758; DOI 10.1186/s12896-020-00625-y; projection curation/sources/orizola-2020-pmc7260758.json | supports | Independently audited raw PMC JATS XML (PMC7260758, 106055 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/orizola-2020-pmc7260758.json. |
| src-ozel-2026-pmc13808019 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13808019/; PMCID PMC13808019; DOI 10.3390/polym18222821; projection curation/sources/ozel-2026-pmc13808019.json | supports | Independently audited raw PMC JATS XML (PMC13808019, 146541 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/ozel-2026-pmc13808019.json. |
| src-reuben-2019-pmc6852909 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6852909/; PMCID PMC6852909; DOI 10.1186/s12866-019-1626-0; projection curation/sources/reuben-2019-pmc6852909.json | supports | Independently audited raw PMC JATS XML (PMC6852909, 191100 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/reuben-2019-pmc6852909.json. |
| src-rile-2026-pmc13456599 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13456599/; PMCID PMC13456599; DOI 10.1002/1873-3468.70414; projection curation/sources/rile-2026-pmc13456599.json | supports | Independently audited raw PMC JATS XML (PMC13456599, 141480 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/rile-2026-pmc13456599.json. |
| src-sackett-2026-pmc13488337 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13488337/; PMCID PMC13488337; DOI 10.1128/aem.00250-26; projection curation/sources/sackett-2026-pmc13488337.json | supports | Independently audited raw PMC JATS XML (PMC13488337, 196331 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/sackett-2026-pmc13488337.json. |
| src-sallam-2026-pmc13565026 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13565026/; PMCID PMC13565026; DOI 10.3390/foods15173112; projection curation/sources/sallam-2026-pmc13565026.json | supports | Independently audited raw PMC JATS XML (PMC13565026, 232532 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/sallam-2026-pmc13565026.json. |
| src-schwartz-2017-pmc5592226 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5592226/; PMCID PMC5592226; DOI 10.3389/fmicb.2017.01717; projection curation/sources/schwartz-2017-pmc5592226.json | supports | Independently audited raw PMC JATS XML (PMC5592226, 177684 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/schwartz-2017-pmc5592226.json. |
| src-shabbir-2026-pmc13727561 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13727561/; PMCID PMC13727561; DOI 10.3389/fmicb.2026.1957002; projection curation/sources/shabbir-2026-pmc13727561.json | supports | Independently audited raw PMC JATS XML (PMC13727561, 241961 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/shabbir-2026-pmc13727561.json. |
| src-skovbjerg-2025-pmc12516879 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12516879/; PMCID PMC12516879; DOI 10.1186/s12879-025-11871-w; projection curation/sources/skovbjerg-2025-pmc12516879.json | supports | Independently audited raw PMC JATS XML (PMC12516879, 144273 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/skovbjerg-2025-pmc12516879.json. |
| src-tardy-2026-pmc13831260 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13831260/; PMCID PMC13831260; DOI 10.1016/j.dib.2026.113456; projection curation/sources/tardy-2026-pmc13831260.json | supports | Independently audited raw PMC JATS XML (PMC13831260, 64201 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/tardy-2026-pmc13831260.json. |
| src-tucci-2025-pmc12418360 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12418360/; PMCID PMC12418360; DOI 10.1002/gch2.202500367; projection curation/sources/tucci-2025-pmc12418360.json | supports | Independently audited raw PMC JATS XML (PMC12418360, 116264 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/tucci-2025-pmc12418360.json. |
| src-turk-dermastia-2026-pmc13590890 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13590890/; PMCID PMC13590890; DOI 10.1093/ismejo/wrag206; projection curation/sources/turk-dermastia-2026-pmc13590890.json | supports | Independently audited raw PMC JATS XML (PMC13590890, 132554 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/turk-dermastia-2026-pmc13590890.json. |
| src-waldron-2026-pmc13689468 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13689468/; PMCID PMC13689468; DOI 10.1128/aem.01574-26; projection curation/sources/waldron-2026-pmc13689468.json | supports | Independently audited raw PMC JATS XML (PMC13689468, 155760 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/waldron-2026-pmc13689468.json. |
| src-wang-2026-pmc12955495 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12955495/; PMCID PMC12955495; DOI 10.1128/spectrum.00521-25; projection curation/sources/wang-2026-pmc12955495.json | supports | Independently audited raw PMC JATS XML (PMC12955495, 117553 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/wang-2026-pmc12955495.json. |
| src-wurtzel-2012-pmc3460626 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3460626/; PMCID PMC3460626; DOI 10.1371/journal.ppat.1002945; projection curation/sources/wurtzel-2012-pmc3460626.json | supports | Independently audited raw PMC JATS XML (PMC3460626, 189797 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/wurtzel-2012-pmc3460626.json. |
| src-xu-2019-pmc6733808 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6733808/; PMCID PMC6733808; DOI 10.1007/s11356-019-05287-8; projection curation/sources/xu-2019-pmc6733808.json | supports | Independently audited raw PMC JATS XML (PMC6733808, 179377 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/xu-2019-pmc6733808.json. |
| src-xu-2026-pmc13807048 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13807048/; PMCID PMC13807048; DOI 10.3390/pathogens15111180; projection curation/sources/xu-2026-pmc13807048.json | supports | Independently audited raw PMC JATS XML (PMC13807048, 172089 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/xu-2026-pmc13807048.json. |
| src-youssef-2024-pmc11003902 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11003902/; PMCID PMC11003902; DOI 10.1007/s12223-024-01128-5; projection curation/sources/youssef-2024-pmc11003902.json | supports | Independently audited raw PMC JATS XML (PMC11003902, 92762 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/youssef-2024-pmc11003902.json. |
| src-zeng-2021-pmc7844134 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7844134/; PMCID PMC7844134; DOI 10.3389/fmicb.2020.606612; projection curation/sources/zeng-2021-pmc7844134.json | supports | Independently audited raw PMC JATS XML (PMC7844134, 161541 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/zeng-2021-pmc7844134.json. |
| src-zerouki-2021-pmc8317367 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8317367/; PMCID PMC8317367; DOI 10.1186/s12864-021-07866-x; projection curation/sources/zerouki-2021-pmc8317367.json | supports | Independently audited raw PMC JATS XML (PMC8317367, 165160 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/zerouki-2021-pmc8317367.json. |
| src-zhang-2013-pmc3679023 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3679023/; PMCID PMC3679023; DOI 10.1371/journal.pone.0066496; projection curation/sources/zhang-2013-pmc3679023.json | supports | Independently audited raw PMC JATS XML (PMC3679023, 153235 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/zhang-2013-pmc3679023.json. |
| src-zheng-2026-pmc13770613 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13770613/; PMCID PMC13770613; DOI 10.1016/j.engmic.2026.100310; projection curation/sources/zheng-2026-pmc13770613.json | supports | Independently audited raw PMC JATS XML (PMC13770613, 119804 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/zheng-2026-pmc13770613.json. |
| metpo-METPO-1000127 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/702 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000127 (GC content, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000429 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1004 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000429 (GC low, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000430 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1005 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000430 (GC mid1, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000431 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1006 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000431 (GC mid2, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000432 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1007 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000432 (GC high, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000531 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1105 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000531 (pH phenotype with numerical limits, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000532 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1106 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000532 (salinity phenotype with numerical limits, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000533 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1107 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000533 (temperature phenotype with numerical limits, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000601 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1111 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000601 (oxygen preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000613 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1123 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000613 (temperature preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000629 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1139 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000629 (halophily preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000631 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1141 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000631 (trophic type, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000666 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1176 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000666 (cell shape, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000697 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1207 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000697 (gram stain, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000698 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1208 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000698 (gram positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000699 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1209 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000699 (gram negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000700 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1210 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000700 (gram variable, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000701 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1211 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000701 (motility, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000702 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1212 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000702 (motile, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000703 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1213 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000703 (non motile, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000801 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1221 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000801 (Aerobic respiration, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000802 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1222 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000802 (Anaerobic respiration, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000806 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1226 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000806 (Disproportionation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000844 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1264 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000844 (Methanogenesis, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000870 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1290 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000870 (sporulation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000871 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1291 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000871 (spore forming, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000872 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1292 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000872 (non-spore forming, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000881 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1293 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000881 (cell length, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000882 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1294 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000882 (cell width, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1003000 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1373 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1003000 (pH growth preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1003021 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1383 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1003021 (pigmentation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1005001 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1399 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005001 (nitrification, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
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
| metpo-METPO-1005038 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1420 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005038 (denitrification, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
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
| metpo-METPO-2000002 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1457 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000002 (assimilates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000003 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1458 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000003 (builds acid from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000004 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1459 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000004 (builds base from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000005 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1460 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000005 (builds gas from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000006 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1461 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000006 (uses as carbon source, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000007 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1462 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000007 (degrades, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000008 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1463 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000008 (uses as electron acceptor, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000009 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1464 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000009 (uses as electron donor, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000010 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1465 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000010 (uses as energy source, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000011 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1466 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000011 (ferments, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000012 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1467 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000012 (uses for growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000013 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1468 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000013 (hydrolyzes, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000014 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1469 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000014 (uses as nitrogen source, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000016 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1471 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000016 (oxidizes, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000017 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1472 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000017 (reduces, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000018 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1473 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000018 (requires for growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000019 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1474 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000019 (uses for respiration, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000049 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1504 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000049 (uses for anaerobic growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000064 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1513 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000064 (tolerates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000065 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1514 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000065 (does not tolerate, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000200 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1520 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000200 (disproportionates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000202 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1522 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000202 (produces, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000210 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1530 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000210 (accumulates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000302 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1561 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000302 (shows activity of, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000517 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1579 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000517 (grows in, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000601 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1581 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000601 (denitrifies, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| native-gate-2d93b4f | just check; ruff + assaymech validate + assaymech.seed_audit + pytest -q | supports | Full native gate passed at commit 2d93b4f (exit 0): ruff passed, assaymech validate passed 148 records, seed_audit returned records=148, metpo_role_rows=93, sources=122, cmm_links=4, and pytest passed 299 tests (3 skipped). |
| vendored-and-template-gates-2d93b4f | just check-vendored; just check-template; scripts/.vendored_canon_ref; workflow/mech-template.json | supports | All 22 governed artifacts matched the pinned claw revision (exit 0), and template/workflow profile checks returned status=current and Workflow profile valid (exit 0). |
| site-build-check-2d93b4f | just build-site; just check-site; build/site/ | supports | Static catalogue built cleanly from commit 2d93b4f and passed check-site (148 records, 149 pages, valid bound hashes and local links). |
| rights-and-history-audit-2d93b4f | LICENSE-DATA; curation/source-catalogue.json; history/records/; 60 Wave 2 XML sources (59 CC-BY-4.0, 1 CC-BY-2.0); 115 Wave 2 history sidecars | supports | All 60 raw Wave 2 XML &lt;permissions&gt; blocks matched recorded SPDX licenses (59 CC-BY-4.0, 1 CC-BY-2.0), all 122 catalogue projection_sha256 digests matched on-disk projections with zero stale/orphan facts, all 54 remediated records retained append-only CREATE+EDIT sidecars (7 untouched records retained CREATE), and all 87 prior Wave 1 / initial-seed records and review bundles remained byte-exact unchanged. |
| wave2-remediation-rereview | Independent adversarial review (3 batch reviewers) + independent remediation re-reviewer; 61 Wave 2 assay records; 7 Blocker AST polarity fixes; 42 Major fixes; 84 Minor fixes | supports | Independent re-reviewer verified 7/7 Blocker AST METPO:2000064/2000065 polarity fixes (0 remaining 'METPO sensitive/resistant to' occurrences), 8/8 METPO overclaim removals, 24/24 verbatim XML and cross-section locator fixes, 0/122 projection SHA mismatches, 0/115 history sidecar mismatches, and PASS verdict with 0 residual Blocker or Major defects. |

## Limits And Additional Notes

- Full coverage applies to the 154 explicitly declared targets (61 Wave 2 microbiology operational assays + 93 METPO inventory rows) at commit 2d93b4f.
- Operational assay records capture specific primary-study methods and stated limitations rather than universal inter-laboratory standardization, detection limits, or organism-level phenotypes.
- External supplementary files and cited third-party guidelines (e.g., CLSI, EUCAST, MIDI Sherlock library inserts, Bruker Biotyper SOPs) were not fetched beyond the 60 retained primary PMC JATS XML articles; deferred parameters remain explicit research_gaps.
- One informational minor wording observation noted by the re-reviewer on tween-80-calcium-opacity-lipase-assay (PMC13451190 xml:#Sec28 prints '1/4 and 1/2 MIC' while '3.125 mg/mL' is derived from 1/2 * 6.25 mg/mL in Sec3) does not affect scientific accuracy or pass status.
- All 60 cited Wave 2 primary XML files are durably imported into the local private literature store (/Users/marcin/Literature via literature ingest --defer, exit 2) and retained in gitignored .temp/agy-20261210-microbio/wave2/xml/, while Google Drive synchronization failed in the current session (literature sync exit 1; publication pending retry).
- Hosted GitHub CI and final merge authorization remain separate user-owned release gates; this review does not merge the branch.
- Three fresh-context independent adversarial reviewers audited the initial 61 Wave 2 records verbatim against raw PMC JATS XMLs and pinned METPO, surfacing 7 Blocker AST METPO polarity inversions, 42 Major findings, and 84 Minor findings.
- Remediation applied 54 append-only assaymech new-history --action EDIT transactions, updated 39 source projections and curation/source-catalogue.json SHA-256 digests, fixed curation/sources/garcia-2026-pmc13040789.json section title ('2,6-DCPIP assay'), and rebuilt curation/metpo-role-inventory.json (93 rows).
- A fourth fresh-context independent read-only re-reviewer verified 7/7 Blocker resolutions, 42/42 Major resolutions, 0/122 projection digest mismatches, and 0/115 history sidecar mismatches at commit 2d93b4f.
- Previous review bundles (20261109T025518Z-independent-initial-assay-seed and 20261210T074202Z-independent-microbio-assay-cohort) remain byte-for-byte intact.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T143003Z-independent-microbio-wave2-cohort
kind: batch
repository: CultureBotAI/AssayMech
title: Independent adversarial scientific review of the 61-assay Wave 2 microbiology
  cohort and 93-row METPO inventory
started_at: '2026-12-10T13:45:00Z'
finished_at: '2026-12-10T14:30:03Z'
reviewer:
  identity: Independent four-agent read-only adversarial review and re-review panel
    (Gemini 4 Neon)
  kind: agent
  model: Gemini 4 Neon
  independence: independent
  independence_basis: Three isolated fresh-context read-only subagent reviewers audited
    all 61 newly curated Wave 2 microbiology operational assay records verbatim against
    raw PMC JATS XMLs, pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f,
    and source projections (identifying 7 Blocker AST METPO polarity inversions, 42
    Major findings, and 84 Minor findings). After the coordinator applied 54 append-only
    assaymech new-history EDIT transactions, a fourth isolated fresh-context read-only
    re-reviewer independently audited all 54 remediated records, 122 source projections,
    93 METPO rows, and 115 history sidecars against raw XMLs and signed off PASS with
    0 residual Blocker or Major defects. None of the four reviewers authored or edited
    any repository file.
skill: .agents/skills/curate-assay/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: All 61 Wave 2 operational microbiology characterization assays (backed by
  60 unique primary CC-BY PMC JATS XML articles) and all 93 rows of curation/metpo-role-inventory.json
  were independently audited against raw XMLs and pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f.
  All 7 Blocker AST METPO:2000064/2000065 polarity inversions, 42 Major findings (8
  METPO overclaim removals, 24 verbatim XML/locator corrections, controls/endpoint
  scope corrections), and actionable Minor findings were remediated via 54 append-only
  assaymech new-history EDIT transactions and verified resolved by an independent
  read-only re-reviewer at commit 2d93b4f (0 residual Blocker/Major findings, 148/148
  valid records, 299 passing tests, 149 static site pages, and all 22 governed artifacts
  unchanged).
source:
  git_revision: 2d93b4fb97d915b4e27e2d75241ae12c49fc0779
  state: git_commit
  inputs:
  - path: LICENSE-DATA
    sha256: ffbf36c282a392528e12d01703134f8b371a5dfecb1bd161c599bc7ac22e20b0
    role: context
  - path: README.md
    sha256: 85cd58794106d937dce6d291c8365eeaf48b8f2b84bfcc940d3a3c26c25e7aea
    role: context
  - path: curation/metpo-role-inventory.json
    sha256: 91eb3c9886a98c27513919524d814b60a73688a00398d23358af5fea04c40755
    role: target
  - path: curation/seed-selection.json
    sha256: 42d2610f3daf7076abfceae92d97f730d2abf7608f52da8e5935dbfa9a7351ee
    role: context
  - path: curation/source-catalogue.json
    sha256: e70999c4eb3db7c5aa318f1924a605e985acd759357c47fbb8395e433d9e31ed
    role: context
  - path: curation/sources/agrawal-2014-pmc4327755.json
    sha256: c968b6560bbbdc91195e323c24a6f8ba69edfd413baa52a745fe45c6252b9d15
    role: context
  - path: curation/sources/aja-macaya-2026-pmc13556242.json
    sha256: 206554cbcbce4f30955cafd69e6dd5f7d381c6d88ba1828d2e5ec5ace98c5120
    role: context
  - path: curation/sources/allard-massicotte-2016-pmc5137498.json
    sha256: 3d1082ff3c691cda395127f0ad6b0c00a220236b16b7bda12b3d8d4420becf77
    role: context
  - path: curation/sources/antunes-2011-pmc3148234.json
    sha256: 96beed283a18fd7226e55c6c85e9141bdc1c3350f693972c7fcf6c7cea806771
    role: context
  - path: curation/sources/asare-2026-pmc13780331.json
    sha256: e85be01d88f747ad0ba294aa23d0df47b6dc3ba4d7778d2d2872c8e816cdb0c5
    role: context
  - path: curation/sources/barnshaw-2025-pmc12607626.json
    sha256: 0102fab77ef0cb54dc45b227fc8f450c7b7b379df2df08f5afdc258a58ed5a7f
    role: context
  - path: curation/sources/butarelli-2026-pmc12911358.json
    sha256: cfb88a783d848c573c187312e7d17b30e24a8e0c8dc98cd0918ab2558532fd10
    role: context
  - path: curation/sources/chen-2023-pmc10443036.json
    sha256: e86c165e1568001b0eba3502ccd05a94402eebe9dce2ab794eb272fe2078c29b
    role: context
  - path: curation/sources/chhibber-2013-pmc3572146.json
    sha256: 7aad8fd2aa0832e8169a24a67e1fa12d89b181caa81bbf8eb18aefc254e0a31d
    role: context
  - path: curation/sources/chung-2021-pmc8600724.json
    sha256: de549209f85c8ca83427c8cfdd23d41dbbdda3136d227650764ce9b8f72bda95
    role: context
  - path: curation/sources/cui-2026-pmc13609358.json
    sha256: 07a305326dbc45bb1fe82364c7562c1e62cd94e08dcf74ffcb85ef7789794ac1
    role: context
  - path: curation/sources/de-almeida-afonso-2025-pmc12290674.json
    sha256: 9e3870450546043d9c58a37852e3c73fa57dd3d61f1b62b9f283f8f6dd4287da
    role: context
  - path: curation/sources/deng-2025-pmc12502750.json
    sha256: b3f2dc0f27a454a72f88339a6cc6bc1c4e2ca7f2e1297aa7d2775161f9b7ecd7
    role: context
  - path: curation/sources/di-luca-2019-pmc6958376.json
    sha256: f82b9b66a56f712fd147a39ac80d69f64d5b446aaed9a340eda4346fda481be0
    role: context
  - path: curation/sources/dieltjens-2020-pmc6952394.json
    sha256: c2a64be2fe1fd376280ff0c97b3dab18b689f5708c92c578682473aa5e5e8313
    role: context
  - path: curation/sources/emerson-2007-pmc1930151.json
    sha256: d3b851806c902b5b05fc103a563e61fed7299674232053c97b2aa036a78af3c0
    role: context
  - path: curation/sources/evelyn-2021-pmc8221884.json
    sha256: b6351aab8c70b53825aa5a464f0e47b6e8214d346603c712ae675c5492f0718d
    role: context
  - path: curation/sources/gao-2026-pmc13556211.json
    sha256: 610caf54bf2f55cf08b9e74dd9c6b93251977238ad1007e6d708fec774ef609d
    role: context
  - path: curation/sources/garcia-2026-pmc13040789.json
    sha256: fd7ac13f6a18bc5cbac1764e8b14293adf620edcb84d4281e6f360a7c395618a
    role: context
  - path: curation/sources/halo-2026-pmc13754142.json
    sha256: ea74e5f45e3845f54f42fbb40789c0abe66c641e9fe8b0b68c0c9f89f01de725
    role: context
  - path: curation/sources/huynh-2015-pmc4382158.json
    sha256: 491f3d967965cbc306521b53f876d8f7eb3a0706713eab0271d0215058b53d14
    role: context
  - path: curation/sources/la-scola-2009-pmc2777307.json
    sha256: 69c88ce99b9b88a0e8c9ff45963faf08202aa3224c089ff595a4e5f8a8c20ea2
    role: context
  - path: curation/sources/larkin-2017-pmc5404565.json
    sha256: ed3fde997a9e9540de45647f03338cb62d5802a543e0b9ca467f0bf8cfb961b0
    role: context
  - path: curation/sources/lehtovirta-morley-2016-pmc4830249.json
    sha256: debf89de00444ec7af94a56a152c283bce39702a8301c590b5c0886446cf8c77
    role: context
  - path: curation/sources/lin-2026-pmc13196923.json
    sha256: abe2d07b8d24772e80fd6d1fc470ba88939caad18afd87484ea2bd53e890aff4
    role: context
  - path: curation/sources/lo-scrudato-2012-pmc3380833.json
    sha256: 857cc6fda0a38914136e83f7a4a7214af266e516b6313726b1a081fee5cf1850
    role: context
  - path: curation/sources/mahfouz-2026-pmc13451190.json
    sha256: 99398166be920f0054305a0559a7a8c5f4c42df774ee943655d6ef95970b8e3c
    role: context
  - path: curation/sources/mailhot-2026-pmc13523501.json
    sha256: 8ae60590029bc027599c97ac14a6ba578c89b3dd0a443397d1b008d697ac65e8
    role: context
  - path: curation/sources/martins-2026-pmc13824110.json
    sha256: 1d05289451c183113a62e4a669eec7db93737f12676b6c6db1c6127b474c851b
    role: context
  - path: curation/sources/massip-2024-pmc11441990.json
    sha256: 0ef2d94c5e1cab933846537bb57321ebca97adffbd70c349d8eec9d48d677d64
    role: context
  - path: curation/sources/metpo.json
    sha256: 0ec1fff01f2ed15582d19b693251c0ffa50e8962359fd69ae9c304185599b0ba
    role: context
  - path: curation/sources/mohammadikouchesfahani-2019-pmc6848837.json
    sha256: 28204a838ee9a67028316df12cdaca18809ff5b245bcd36ece9b5758dc833fc2
    role: context
  - path: curation/sources/molale-tom-2024-pmc10845987.json
    sha256: 7b72e7d5f5ad9086c0eff0fcc6a745c6f9ebb6852b9261bfe0cc1747ae957be4
    role: context
  - path: curation/sources/mulcahy-2008-pmc2581603.json
    sha256: c66083bdd7d3cdb977b4916ac7e5d26cde369f46e2fb7c821c2b526d13a24e22
    role: context
  - path: curation/sources/natale-2026-pmc13830476.json
    sha256: a8a2c21a8dd10c6bf1fae789dc62e5657ac86d7760da09b104a9d20a74b9aed1
    role: context
  - path: curation/sources/noe-2026-pmc13055311.json
    sha256: ec8a688e128e34ddbbc5acd5313d7582e9ed9d0ce77d8501b1a8cd294f531679
    role: context
  - path: curation/sources/nong-2026-pmc13846085.json
    sha256: 203f2a19e3d1aab252b8e54afa9b75fff72de0f9006db9bfe9e1a654fb201909
    role: context
  - path: curation/sources/ohyama-2026-pmc13689481.json
    sha256: 3ee337cbb4732b06a8fa57e32248626845ebc54ed62459b709c4d583a212c0b8
    role: context
  - path: curation/sources/okada-2026-pmc12959844.json
    sha256: 2abf8cc10bf1ba8e7a4023d72a056dc5ae137b853bf4649ce331df3d16e4be08
    role: context
  - path: curation/sources/orizola-2020-pmc7260758.json
    sha256: b64d58f78757f135d03136273dc184143c2d429dc2c929fd0450184df766195c
    role: context
  - path: curation/sources/ozel-2026-pmc13808019.json
    sha256: 031624749d2377c32e94595f53ddfb1f36d6f47204e2c0e6e467072a6dc3b68d
    role: context
  - path: curation/sources/reuben-2019-pmc6852909.json
    sha256: dc1c9d806c4249f69e075357528568014e3515e2f54bd259b258bef4d2b4240a
    role: context
  - path: curation/sources/rile-2026-pmc13456599.json
    sha256: 84feca3c81fe254d9f62553504324e878ed10708c34b3f6eb5b415c3a6f2a5a4
    role: context
  - path: curation/sources/sackett-2026-pmc13488337.json
    sha256: 70b73f9c6e841d5c866b908a15831501678e538f59cc2e30b588f31fe1b19f55
    role: context
  - path: curation/sources/sallam-2026-pmc13565026.json
    sha256: 1a134a6a8ab38b4900b4f1e3145c2a6414314d3f7c754e19f1096583d78244d1
    role: context
  - path: curation/sources/schwartz-2017-pmc5592226.json
    sha256: e6b2bd93ad04b183bb54cf20283df5b3272d0d15d988fe0ac0709b260398013a
    role: context
  - path: curation/sources/shabbir-2026-pmc13727561.json
    sha256: 92085cb9d390e4ef1bdefff42cf46022d044077b80e89abdde01ba9e60697b8a
    role: context
  - path: curation/sources/skovbjerg-2025-pmc12516879.json
    sha256: 1abd18750f0f3ee4b9b8250d7684145a6f12b1eae681292a5b24a01d1728f553
    role: context
  - path: curation/sources/tardy-2026-pmc13831260.json
    sha256: 594e13a31d979e16ccce88dfbc6357fb04bf399f3d04b2ed345e47221a1895f0
    role: context
  - path: curation/sources/tucci-2025-pmc12418360.json
    sha256: 2c38aef8ab13693e058a442d6db6117de6a6a5c978b7c4a66306bc41b22628e7
    role: context
  - path: curation/sources/turk-dermastia-2026-pmc13590890.json
    sha256: 67f6aeb0b8985bf0cdcfb578e5eb0a4368248638e4d616e8992ee138bef78819
    role: context
  - path: curation/sources/waldron-2026-pmc13689468.json
    sha256: fb76204b37cf15c309ca71de99fe8ec2c260d3d0a98d80c95cf58f66a31286d1
    role: context
  - path: curation/sources/wang-2026-pmc12955495.json
    sha256: 479c073c86717823d5e86f6e9ec6826b3626d7f27005820936af26b3a38d1f0c
    role: context
  - path: curation/sources/wurtzel-2012-pmc3460626.json
    sha256: 5563ddecb5fd3a4fe2b6b8e94bb036c570ef85142d5642a1e4177cf4deca3084
    role: context
  - path: curation/sources/xu-2019-pmc6733808.json
    sha256: e67cf4996c754a7ba1306ba4a72298b561694fbcfaa2d2176edcc0afa12c2219
    role: context
  - path: curation/sources/xu-2026-pmc13807048.json
    sha256: 8cc099b369d4d65bcfa64a6450b1c08fe5849c7b0bc821f02239e5f754d21ebf
    role: context
  - path: curation/sources/youssef-2024-pmc11003902.json
    sha256: 15ad14dbeac95cca0a872d3406bf823c8086fbf3dde5677affc0b0ecc19f4036
    role: context
  - path: curation/sources/zeng-2021-pmc7844134.json
    sha256: 5dcf614a57ba162324dcafec018e43f9c56b1360e424cc04312837b3d7e10b9c
    role: context
  - path: curation/sources/zerouki-2021-pmc8317367.json
    sha256: a79d79504668057ba4f67cbaae59ad0d97f2062c45eff97e7aecf24ae23255b4
    role: context
  - path: curation/sources/zhang-2013-pmc3679023.json
    sha256: ff241312a3f3faabd555fd3d916b17459e65f1cfbd97924d0e9a893186ad0cb3
    role: context
  - path: curation/sources/zheng-2026-pmc13770613.json
    sha256: 5f17eb028b097b4672a73942ae6fed4372b5f11e061672032eac3004f45297f1
    role: context
  - path: data/assays/abts-spectrophotometric-laccase-assay.yaml
    sha256: 3283638574b5a54c3c914c535a3242e5c113321bb014c1be65b0f04c2ee4136a
    role: target
  - path: data/assays/acc-deaminase-dnph-colorimetric-assay.yaml
    sha256: 2cbd87cdd2e686ca32d51ddea0dba98dbfd47de7f2bb6c4d525eab5bec534957
    role: target
  - path: data/assays/acetylene-block-n2o-denitrification-assay.yaml
    sha256: d9f0a1d1423f4f9501012ab014157bf5341ad34b699d9e4202c75f1459617ecd
    role: target
  - path: data/assays/adler-capillary-chemotaxis-assay.yaml
    sha256: efac250d79717322122dffe1af8ad4347e7a758d7bf6dadebb46c0c1a04d239d
    role: target
  - path: data/assays/aerobic-methanotrophy-headspace-gc-assay.yaml
    sha256: 619cd4ffa36ee98f1c3a90be4e9ceb61c52f010d5b4ad361e5c01793dceed7de
    role: target
  - path: data/assays/ahl-chromobacterium-cv026-biosensor-assay.yaml
    sha256: 025600e99a01394ee5563222ce75e5ec4b251982b9c3da010ca99a22da1271ab
    role: target
  - path: data/assays/arginine-dihydrolase-mineral-oil-assay.yaml
    sha256: b4df9c31af94b8b63f59371a9de40938dda5f5c9cc17bee620bc3100f9fdb801
    role: target
  - path: data/assays/autoaggregation-spectrophotometric-assay.yaml
    sha256: 537420d8acd5294147af4067b215401138b41a129739d1eeb4159d6cae2b32a7
    role: target
  - path: data/assays/auxotrophy-minimal-medium-rescue-assay.yaml
    sha256: 7370edc44de518e6eb2eb31b3aa53243c47858eee78e4313ccbb3801673b9387
    role: target
  - path: data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml
    sha256: 21fcd3de9596ee245e57e2e66e7c67ee5bad4c2dce6fe2ed80c26a1e74fca804
    role: target
  - path: data/assays/bacteriocin-cfs-agar-well-diffusion-assay.yaml
    sha256: 76a91e2f4ba31c5781cf347cb0b6e9ff2d598ae6bfc00677efd6b1a968eec77b
    role: target
  - path: data/assays/batch-ammonia-oxidation-nitrification-assay.yaml
    sha256: eb4a72624028fb795857005549df8612c8ffacd1bdf8130a4ace17378d05b0f2
    role: target
  - path: data/assays/bile-esculin-azide-agar-assay.yaml
    sha256: ba90d1e0496316035eb9577938f2c529ddc2f4b9328a8c6ecbc98652eca92305
    role: target
  - path: data/assays/birchwood-xylan-congo-red-xylanase-assay.yaml
    sha256: 5a73ce2ce5bc2c84f0424fafc782fe540708cf1edd6a3bf109d3d6cba5bb269b
    role: target
  - path: data/assays/candida-serum-germ-tube-assay.yaml
    sha256: 58cd98e20627c4ab51183a614af598fea6de027f754dc5da3664963d1b034596
    role: target
  - path: data/assays/chemolithotrophic-sulfur-oxidation-ic-assay.yaml
    sha256: 2f129fb9bb414b26a47bf255f84c46d1fac22ad6017c182a0d3904641daacf42
    role: target
  - path: data/assays/clark-electrode-oxygen-respiration-assay.yaml
    sha256: 1af72644d1c129d97a5ea5cd8fa93cc57f72c8c87b9b9afb72eacdeca5049e81
    role: target
  - path: data/assays/colloidal-chitin-lugols-chitinase-assay.yaml
    sha256: f3af5a8f8b2a1cde9e880e02d1912e3c162d6dade180d166c2982ebdeb73bbd9
    role: target
  - path: data/assays/congo-red-rdar-colony-biofilm-assay.yaml
    sha256: 70fa4753941b85bbf5bdb3b9d83001fc53f1e5cd3011f3476d440c7d7a135242
    role: target
  - path: data/assays/dapi-epifluorescence-total-cell-count-assay.yaml
    sha256: d4eb6c3f978956786b89d82ffd34d737cfc8365d86f484c2c1ad0814136fc8ef
    role: target
  - path: data/assays/dna-gc-content-hplc-nucleoside-assay.yaml
    sha256: e92e71703261fc93c0656c8859947de633525fb88688b0cf733b7ee3c2f688a5
    role: target
  - path: data/assays/egg-yolk-mcclung-toabe-lecithinase-assay.yaml
    sha256: 6b65547e0868727501ff5fce8aeb889a07bfa2627a3e7484014da9df4697de5d
    role: target
  - path: data/assays/endospore-germination-od600-kinetics-assay.yaml
    sha256: e5d4410c06f55af38c4f9a9842dfbc66e6d6a6a3a1d945b0b6998254fb2c49a6
    role: target
  - path: data/assays/eps-phenol-sulfuric-microplate-assay.yaml
    sha256: c9db2e57024ee7d66eeef05ad3203b3e237acc82976f29e7f57d70fd57f0e924
    role: target
  - path: data/assays/esbl-combination-disk-confirmation-assay.yaml
    sha256: ab63279bb775f95425b0ebce69a2fb84b4b16f05358040b37233e53d02bb8ea8
    role: target
  - path: data/assays/etest-gradient-strip-mic-assay.yaml
    sha256: fda48e2a1d66fb2018e6ed82016e1855b39f7011d3864e43e247bd5809567a75
    role: target
  - path: data/assays/fame-midi-gc-chemotaxonomy-assay.yaml
    sha256: 1340577b8a8e4a3a21e64395ee2a1d8c0897fc7bf1481893f3036dc9608c6f57
    role: target
  - path: data/assays/filter-mating-conjugation-frequency-assay.yaml
    sha256: 2988a047c8d3e54916a75692b71498b1d6abc71f3594a8c96c5e2dd68c461ae7
    role: target
  - path: data/assays/flow-cytometry-pi-viability-assay.yaml
    sha256: adc2129839e5e9f0390b7ce0f9473ed725d5bebb1de27b3ad78296d19f7be9f6
    role: target
  - path: data/assays/ftir-biotyper-whole-cell-typing-assay.yaml
    sha256: dcb99135705017036baf5750464188bf448acac0094e922a9a44ff8ccf9cd308
    role: target
  - path: data/assays/gravimetric-dry-cell-weight-od600-assay.yaml
    sha256: edfc696f8bcb286af9152728e9f8ef5057eeea35093857f017a8e251a5a480c1
    role: target
  - path: data/assays/hungate-roll-tube-anaerobic-isolation-assay.yaml
    sha256: e16b66a2f5d76c66e1fe0c69e307447d6354094f05e90df99f29a5a499e9cdf8
    role: target
  - path: data/assays/hydrocarbon-degradation-2-6-dcpip-assay.yaml
    sha256: 4d21ed3b3a570421b93d3f19fcced72e3193ae03659001c2c4178754f7ca7344
    role: target
  - path: data/assays/hydrogenotrophic-methanogenesis-gc-assay.yaml
    sha256: c6d26c089da3615b3fb5a666e8fa403804582793e36e7b54579de107c0252f59
    role: target
  - path: data/assays/hypermucoviscosity-string-test-assay.yaml
    sha256: 22388cdaabe6a285bbba483bdaed1f7b13247f0bbd54106269c86dcbcbe8ff40
    role: target
  - path: data/assays/inorganic-sulfur-disproportionation-assay.yaml
    sha256: 8af6e54d6942d251897c0074b07ba1ca01c8d09ac42964701debc64d1a5bf743
    role: target
  - path: data/assays/isothermal-microcalorimetry-tam-growth-assay.yaml
    sha256: f67eeb60255d54102dd032cec8c4ebe41b28c5befc93b0f6dac492c8ec0c274f
    role: target
  - path: data/assays/l-asparaginase-phenol-red-plate-assay.yaml
    sha256: be465ad0695f710b91bcc8868599d19651808e127aaca438ddc1eb66835728d8
    role: target
  - path: data/assays/maldi-tof-blood-culture-identification-assay.yaml
    sha256: f76e1b1b156d143cf5d643cd2a2d80b8691f35cb929dd12e20ed9925bd3cd1ff
    role: target
  - path: data/assays/mbec-calgary-peg-biofilm-assay.yaml
    sha256: 13e4b89660bd1575a891c72923cd5cae921003d961bbd13d06e20e9bb06bbc6f
    role: target
  - path: data/assays/mcim-ecim-carbapenemase-inactivation-assay.yaml
    sha256: 7664909febf283d0e4efc1a21e6e57911b010ad23babbffdbec6818dbebe8855
    role: target
  - path: data/assays/natural-competence-transformation-frequency-assay.yaml
    sha256: 71904fbbde3554591d478950dd7381289f5a2c1d62af04eb6cd7f87836e1703a
    role: target
  - path: data/assays/nitrocefin-ampc-betalactamase-kinetic-assay.yaml
    sha256: e746324a351582cdc058f27390c089dc839e97455a93277c76fcd4a07003f822
    role: target
  - path: data/assays/novobiocin-disk-susceptibility-assay.yaml
    sha256: ccd79783123fe3a704d32927273079b803ffb1a76f83370a214ce4f99d43d52d
    role: target
  - path: data/assays/o129-vibriostatic-disk-susceptibility-assay.yaml
    sha256: 2afe719c69965f19abf454c1674781f94472eb299b70c7fdcdf4d18a7154d71f
    role: target
  - path: data/assays/optochin-disk-susceptibility-assay.yaml
    sha256: 19315de6284097dc0226b17225c93c08fe4bea89ce5292533215181f5be79a17
    role: target
  - path: data/assays/phage-adsorption-rate-kinetics-assay.yaml
    sha256: fae7a94fa3ea6d1230fd3f9038465cf1da89b64e0d19d24d92f87a48872f796f
    role: target
  - path: data/assays/phage-one-step-growth-burst-size-assay.yaml
    sha256: e55c45889ab224995f9957968cfe9f5e79aed5d401cbd92af89d0ad52b7a7f7b
    role: target
  - path: data/assays/phb-crotonic-acid-uv-235nm-assay.yaml
    sha256: 2c1c4b9854f8dcb4e0ee27d0444d2ba30c53aed6a1b417b857ed96548957002e
    role: target
  - path: data/assays/pnpp-acid-phosphatase-colorimetric-assay.yaml
    sha256: 4f318dabc71350506afca9178f1c34fbbfe6f8cacd6b1ae91f9dd66afa32e69b
    role: target
  - path: data/assays/pseudomonas-pyocyanin-chloroform-extraction-assay.yaml
    sha256: 57da8879fb5d8942a532b9057405f80d089a4cd7c75e016cf19303a2b67e52ec
    role: target
  - path: data/assays/respiratory-quinone-hplc-chemotaxonomy-assay.yaml
    sha256: bb8fb1dd4e4c7be0aec468b69763951a270de63c23835ce11dd0cbe8f1700654
    role: target
  - path: data/assays/simulated-gastric-intestinal-acid-bile-survival-assay.yaml
    sha256: d8080ebfc4eb5ce754c161813357890c07fdcdc45a09c92e8043f1a33bb427e3
    role: target
  - path: data/assays/sodium-phytate-cobalt-chloride-phytase-assay.yaml
    sha256: ecdc58097be172b97a84f0e56a0d5c21ee04cc3093dea01227d22698a12110cf
    role: target
  - path: data/assays/sole-nitrogen-source-minimal-growth-assay.yaml
    sha256: 6c0b10f4e99ed09fa4691ef065b907d6d5b631a28bbcc94a3231230298c8ceb7
    role: target
  - path: data/assays/subsurface-agar-stab-twitching-motility-assay.yaml
    sha256: 3aee5a4a7a562934c1d36a55e0aa8b2dff219b9028cb35e3b4f5b64c15aad65d
    role: target
  - path: data/assays/sulfate-reduction-srb-batch-assay.yaml
    sha256: 5cd1ee08af9b6e3574dab49537469053b490224f72990733b135e2e6b2125647
    role: target
  - path: data/assays/surface-desiccation-survival-cfu-assay.yaml
    sha256: c16e8af58bd9014af4b97fd38d0d125fd1709fb56ec1d688035bc60ec8f491a7
    role: target
  - path: data/assays/tellurite-enzymatic-reduction-500nm-assay.yaml
    sha256: 72af8685b04928eb872d5307000d7b96b1c019adabfc5db7f4922c0f754db83f
    role: target
  - path: data/assays/tween-80-calcium-opacity-lipase-assay.yaml
    sha256: 2f13e14766a04f16d77350ec8a8973644fb1be249e52b4bd9290ca678a0a69c9
    role: target
  - path: data/assays/wet-heat-spore-d-value-inactivation-assay.yaml
    sha256: 644fc0c24ad58352cc37670dfc995158a5fb27554de96bc3c799ec72d0309a69
    role: target
  - path: docs/seed-provenance.md
    sha256: f6ee3ce52e16fb33caa118e9dffd8656bbd789dde131e3307eecdc1f5e520712
    role: context
  - path: history/records/abts-spectrophotometric-laccase-assay/2026-12-10T133144Z-assay-microbio-curation-2ed43a.yaml
    sha256: 3ad6c3199d2225b91d7c74240aaefbcfcab3a4b92ae60a2bc1b6c9eaf8f7e881
    role: context
  - path: history/records/abts-spectrophotometric-laccase-assay/2026-12-10T140920Z-assay-microbio-curation-120d11.yaml
    sha256: ce9de9e6f1ed5fde14a70ddfe7abb3550aa8fc1e3f51ff499d7f5683bb730826
    role: context
  - path: history/records/acc-deaminase-dnph-colorimetric-assay/2026-12-10T133155Z-assay-microbio-curation-eddaa8.yaml
    sha256: 9ad7996b7dbe9fa79fd53937754928ed80b67d48277e22c4705f6d85e951496b
    role: context
  - path: history/records/acc-deaminase-dnph-colorimetric-assay/2026-12-10T140928Z-assay-microbio-curation-1ebd2c.yaml
    sha256: 916798accff0af0db885b749305547e90ed7dc15a16e25bc62a83abd0bc7db07
    role: context
  - path: history/records/acetylene-block-n2o-denitrification-assay/2026-12-10T133214Z-assay-microbio-curation-3bbec5.yaml
    sha256: 92b96acb5334d441c219b20118b4fe2b93374d6881f29c773665f90663a1aef9
    role: context
  - path: history/records/acetylene-block-n2o-denitrification-assay/2026-12-10T140939Z-assay-microbio-curation-231e3b.yaml
    sha256: 52f90a3c51a226761029985ad3f6b56e038e6b678ca6c55d3fd83afc36777db4
    role: context
  - path: history/records/adler-capillary-chemotaxis-assay/2026-12-10T133226Z-assay-microbio-curation-b2d8a7.yaml
    sha256: ac79eb021087e67391b8b0d70f336b80ceb22da0be15c25d4c60c5ebfb0c5342
    role: context
  - path: history/records/adler-capillary-chemotaxis-assay/2026-12-10T140947Z-assay-microbio-curation-2633cd.yaml
    sha256: bae6e18f5168a8fa2a5abcb1a59de520fe6ec35b2832cdc713b258fb095cc7cb
    role: context
  - path: history/records/aerobic-methanotrophy-headspace-gc-assay/2026-12-10T133237Z-assay-microbio-curation-8a95a2.yaml
    sha256: df02adf68590198d89ae7ceea1b582863e5ca2ffc21262ac3dfe18cad9d99fed
    role: context
  - path: history/records/aerobic-methanotrophy-headspace-gc-assay/2026-12-10T140956Z-assay-microbio-curation-f57108.yaml
    sha256: c027a5e5282454e0abf0a6ebff26f733a23a4d841ec164bfd45af77e680fffdc
    role: context
  - path: history/records/ahl-chromobacterium-cv026-biosensor-assay/2026-12-10T133247Z-assay-microbio-curation-1732a9.yaml
    sha256: 0ca306c2d3dadbd19e845c3bd5bf17e60576cb1eb62af9ea6837b5da3cdc5677
    role: context
  - path: history/records/ahl-chromobacterium-cv026-biosensor-assay/2026-12-10T141005Z-assay-microbio-curation-419553.yaml
    sha256: c5097a0a249def2d3716056c7b2048f38a60e5f7f6e7563cbda693a13f830c1b
    role: context
  - path: history/records/arginine-dihydrolase-mineral-oil-assay/2026-12-10T133258Z-assay-microbio-curation-3d7530.yaml
    sha256: abf0b4843f350fb8c45a7c5b3664ca275a6b13624f916587493f8f25af61ee8c
    role: context
  - path: history/records/autoaggregation-spectrophotometric-assay/2026-12-10T133309Z-assay-microbio-curation-4b2cb1.yaml
    sha256: 5049eb2ac6cdd8e8c016c7fde377a82ef52e2247607e56ec6cac16fa4a3c15cc
    role: context
  - path: history/records/autoaggregation-spectrophotometric-assay/2026-12-10T141013Z-assay-microbio-curation-4c68a8.yaml
    sha256: 6756e230216cc3eacbcbfd90f1144da822a844479c07b309ee2384146a365351
    role: context
  - path: history/records/auxotrophy-minimal-medium-rescue-assay/2026-12-10T133322Z-assay-microbio-curation-5a9a11.yaml
    sha256: 0649817d85356ffc5b1f0e03bc02e423546a3aad928585acef7c13213c6a78a4
    role: context
  - path: history/records/auxotrophy-minimal-medium-rescue-assay/2026-12-10T141022Z-assay-microbio-curation-494ba2.yaml
    sha256: f84599a3c5d5a4efe8d0c95ba05c0d35a664687fe8cc6ee0c04614e36b4e5583
    role: context
  - path: history/records/bacteriochlorophyll-carotenoid-hplc-pigment-assay/2026-12-10T133334Z-assay-microbio-curation-265ae0.yaml
    sha256: 9047565a39d2a443299d8c4fbedd207bc06530e3321537864449dfe46a330067
    role: context
  - path: history/records/bacteriochlorophyll-carotenoid-hplc-pigment-assay/2026-12-10T141030Z-assay-microbio-curation-7705df.yaml
    sha256: 27f28897e18cacbb34b1de7f0a33c450ba3fec851292c0571386d2f700c25aea
    role: context
  - path: history/records/bacteriocin-cfs-agar-well-diffusion-assay/2026-12-10T133347Z-assay-microbio-curation-38ca64.yaml
    sha256: d634b0da01c2fd0abf6464f356ed8f088548c282fa751f07870df3e3216987df
    role: context
  - path: history/records/bacteriocin-cfs-agar-well-diffusion-assay/2026-12-10T141037Z-assay-microbio-curation-57d06f.yaml
    sha256: 3d344b13c635928b85b1834357ec30aed648ec2bd757227f748bbc70aff7125c
    role: context
  - path: history/records/batch-ammonia-oxidation-nitrification-assay/2026-12-10T133358Z-assay-microbio-curation-f94260.yaml
    sha256: 7dcace1fa88755f8318a7b875adb851c25ba0d56ae18b8ee85e2144dd213f28a
    role: context
  - path: history/records/batch-ammonia-oxidation-nitrification-assay/2026-12-10T141045Z-assay-microbio-curation-2ed916.yaml
    sha256: f0387d34751a697fd778788f478dfca2741300a711c5985b9e0b1b47da93be82
    role: context
  - path: history/records/bile-esculin-azide-agar-assay/2026-12-10T133411Z-assay-microbio-curation-195039.yaml
    sha256: e11fcf743cddd3c7350227631d2a6b93674cf44087a4be2bc8c55e8e72705d45
    role: context
  - path: history/records/birchwood-xylan-congo-red-xylanase-assay/2026-12-10T133424Z-assay-microbio-curation-8bf071.yaml
    sha256: 46cacf6a19a495ef75d9cc4cf166581dd4e483ba7f806914ec3d1c36e3a5ac21
    role: context
  - path: history/records/candida-serum-germ-tube-assay/2026-12-10T133436Z-assay-microbio-curation-d40332.yaml
    sha256: 0743a4d3a0e0a7b17f1891b5f6e3ab843dfe84ba65f924a70dc637318838bbb9
    role: context
  - path: history/records/chemolithotrophic-sulfur-oxidation-ic-assay/2026-12-10T133446Z-assay-microbio-curation-8c801b.yaml
    sha256: d252ccddcbf2b713cbe6b83680b0ca41cd6a72db1d4142563acb50cebd9258ca
    role: context
  - path: history/records/chemolithotrophic-sulfur-oxidation-ic-assay/2026-12-10T141052Z-assay-microbio-curation-2accbf.yaml
    sha256: f68bcc5d9a7cd6041424e8e44e1c0ff0e53924eea709c3b883accb7bb77cc174
    role: context
  - path: history/records/clark-electrode-oxygen-respiration-assay/2026-12-10T133458Z-assay-microbio-curation-f37fbf.yaml
    sha256: be80774528807f5c645c94a54e67a7904933c3915190f6097d29fc0f7e8b8520
    role: context
  - path: history/records/colloidal-chitin-lugols-chitinase-assay/2026-12-10T133509Z-assay-microbio-curation-bc64fa.yaml
    sha256: 0fdfe9034b78c0aae888cb1d959648c2bdc1426c4b9f6beeaa42a45b747e7d01
    role: context
  - path: history/records/congo-red-rdar-colony-biofilm-assay/2026-12-10T133520Z-assay-microbio-curation-9518aa.yaml
    sha256: ecf7324fa10305e4e08a30090669d7eda4aa7aaaedee1105b9e4d1fae39f23c3
    role: context
  - path: history/records/dapi-epifluorescence-total-cell-count-assay/2026-12-10T133532Z-assay-microbio-curation-d94c45.yaml
    sha256: d7a52a1cb0fd99f6d4b965b0ca3514c11a2aa61f8f19c36a0abadfd499f69fc7
    role: context
  - path: history/records/dapi-epifluorescence-total-cell-count-assay/2026-12-10T141059Z-assay-microbio-curation-a8cb33.yaml
    sha256: 89f39328ca7d7b2d90a981f8c9ea5decb0f485cf55d7fecf501f0437bcb84098
    role: context
  - path: history/records/dna-gc-content-hplc-nucleoside-assay/2026-12-10T133545Z-assay-microbio-curation-587077.yaml
    sha256: 028003fba33d74b0de7bbb703393426242fcde5f97adc65acca6b16946d7914e
    role: context
  - path: history/records/dna-gc-content-hplc-nucleoside-assay/2026-12-10T141108Z-assay-microbio-curation-6afbb8.yaml
    sha256: 9fd92a49efd995e14ae075d7f52244e732342422923c7667139cf3c74387c0e7
    role: context
  - path: history/records/egg-yolk-mcclung-toabe-lecithinase-assay/2026-12-10T133557Z-assay-microbio-curation-afce4c.yaml
    sha256: fbf2684e48a4a8fbe402fd0ccd8e852fd4d622c124c8433e0995eace3f132528
    role: context
  - path: history/records/egg-yolk-mcclung-toabe-lecithinase-assay/2026-12-10T141116Z-assay-microbio-curation-e7997a.yaml
    sha256: de1a83641f9026e9a2128a25bf6bb6126731c668e6522c05942db6166d83dcf1
    role: context
  - path: history/records/endospore-germination-od600-kinetics-assay/2026-12-10T133608Z-assay-microbio-curation-8d00f1.yaml
    sha256: 1ca88fb3733b1d8b4266cbcd336c896987aae51fa0d0fba15d648ce143b751cd
    role: context
  - path: history/records/endospore-germination-od600-kinetics-assay/2026-12-10T141125Z-assay-microbio-curation-18709b.yaml
    sha256: ba8324c9ba03c13b40363360b769994b2305a85dd20084c8390516c28db4b2f0
    role: context
  - path: history/records/eps-phenol-sulfuric-microplate-assay/2026-12-10T133619Z-assay-microbio-curation-331dc1.yaml
    sha256: a6450014a1393cd7d9f63e9769678ec937115eb17b8887c4de0bae160df2a3fa
    role: context
  - path: history/records/eps-phenol-sulfuric-microplate-assay/2026-12-10T141133Z-assay-microbio-curation-47242c.yaml
    sha256: 2da6c41deb6623395d987ebfa3680afa990b52369711ea5c7a955ec6d4f74e0c
    role: context
  - path: history/records/esbl-combination-disk-confirmation-assay/2026-12-10T133631Z-assay-microbio-curation-92d7d4.yaml
    sha256: 4e9b24e697068880e8fea5aaae913b1dcd9e1f900a3df6277d5f4da3045d37ff
    role: context
  - path: history/records/esbl-combination-disk-confirmation-assay/2026-12-10T141142Z-assay-microbio-curation-5edb73.yaml
    sha256: 9b4e1e74a38e8b3e602168480dd62ad1a58f1ac10fa56f3052fb7cf1f8408cdd
    role: context
  - path: history/records/etest-gradient-strip-mic-assay/2026-12-10T133641Z-assay-microbio-curation-24184c.yaml
    sha256: 94c30ead2498b66a60ce4fe853e8f8f1845a7240593054c6e5814094d0e88e16
    role: context
  - path: history/records/etest-gradient-strip-mic-assay/2026-12-10T141150Z-assay-microbio-curation-9292bd.yaml
    sha256: bd682cc813a2415f72fd9fe6343a81052c4cd95e232930d48d02b32ac8f62365
    role: context
  - path: history/records/fame-midi-gc-chemotaxonomy-assay/2026-12-10T133652Z-assay-microbio-curation-af12f1.yaml
    sha256: d8ed02314ff8c252063ca1225d2836526aeee6044f0771d5e56237e7fea28973
    role: context
  - path: history/records/fame-midi-gc-chemotaxonomy-assay/2026-12-10T141200Z-assay-microbio-curation-bd3842.yaml
    sha256: fd9327865e343ea37f8125421ab0e21d0b11199af8866e33f5ceb787b86f5ef4
    role: context
  - path: history/records/filter-mating-conjugation-frequency-assay/2026-12-10T133704Z-assay-microbio-curation-df5e18.yaml
    sha256: 974c1549a6829ede096e62b34928d28ce7c6edab711094c1cfbe6f3f15458892
    role: context
  - path: history/records/filter-mating-conjugation-frequency-assay/2026-12-10T141209Z-assay-microbio-curation-4589ef.yaml
    sha256: 5bf79641cc6effb8b55e0104e38d0057175bb1da980f8b8fe8c2847364f80442
    role: context
  - path: history/records/flow-cytometry-pi-viability-assay/2026-12-10T133716Z-assay-microbio-curation-d90c5c.yaml
    sha256: 23139278e37ff2d4933b17ba174a525f02efd4ba393b17bd5dc5f0e09a351faf
    role: context
  - path: history/records/flow-cytometry-pi-viability-assay/2026-12-10T141218Z-assay-microbio-curation-4849f7.yaml
    sha256: 93de15155e3dafd8a5e3d080f4c55a87331325b03d11ac3a3f041a9b642dc2d8
    role: context
  - path: history/records/ftir-biotyper-whole-cell-typing-assay/2026-12-10T133728Z-assay-microbio-curation-46bcb3.yaml
    sha256: 3425e8c8b96bb796545f25b10424207d4483f5311b49ed3754591d72f36ab413
    role: context
  - path: history/records/ftir-biotyper-whole-cell-typing-assay/2026-12-10T141226Z-assay-microbio-curation-165b0a.yaml
    sha256: 8f3d125c1be276001afc0feb7f746ee6f2c59c93bb3c25395bfdd600a5a5509e
    role: context
  - path: history/records/gravimetric-dry-cell-weight-od600-assay/2026-12-10T133742Z-assay-microbio-curation-446d29.yaml
    sha256: a17cacb53dac2d5547ae38f2af2ff1846ba6614ae6437db4321191500b4a03fd
    role: context
  - path: history/records/gravimetric-dry-cell-weight-od600-assay/2026-12-10T141234Z-assay-microbio-curation-af8bf4.yaml
    sha256: 868f1c3e626a743f44dd9fa8bee82f152d320fe2b5757da7ca1e4d167b2bde0a
    role: context
  - path: history/records/hungate-roll-tube-anaerobic-isolation-assay/2026-12-10T133754Z-assay-microbio-curation-1fc19e.yaml
    sha256: d9c80c719f1de86537be459b1de381dd0ff2c1d906b0f268a1259d4a3ce9d49a
    role: context
  - path: history/records/hungate-roll-tube-anaerobic-isolation-assay/2026-12-10T141243Z-assay-microbio-curation-d552a1.yaml
    sha256: 58639a82ce5038aff322b068dde113d23eb151b8d7e0cdd00b92ddd89c4f3efd
    role: context
  - path: history/records/hydrocarbon-degradation-2-6-dcpip-assay/2026-12-10T133806Z-assay-microbio-curation-ea00f3.yaml
    sha256: ddc64b839153c7a2fd5929cf5e032144286abb7b33bc3e56880375814bfa5976
    role: context
  - path: history/records/hydrocarbon-degradation-2-6-dcpip-assay/2026-12-10T141251Z-assay-microbio-curation-2303d6.yaml
    sha256: 93b7e0f64707a69812fe72db4702b224790421cfbf73e4da5421ba8050d03758
    role: context
  - path: history/records/hydrogenotrophic-methanogenesis-gc-assay/2026-12-10T133817Z-assay-microbio-curation-d813c0.yaml
    sha256: 09bc52a76ad0a4ede75f7baaf10b66bf40961e1054463d85b874cd844cd09760
    role: context
  - path: history/records/hydrogenotrophic-methanogenesis-gc-assay/2026-12-10T141259Z-assay-microbio-curation-7c0741.yaml
    sha256: 554b60f90eafe329df53244ec9fa54f3b2867f24c7aeb05204e346d57df945c8
    role: context
  - path: history/records/hypermucoviscosity-string-test-assay/2026-12-10T133829Z-assay-microbio-curation-ac9268.yaml
    sha256: acf3a7a270524af0a0f4630815f889a7f0780a7cbef90ffade74b86f2489f6f7
    role: context
  - path: history/records/hypermucoviscosity-string-test-assay/2026-12-10T141308Z-assay-microbio-curation-608e67.yaml
    sha256: da27d44d1104c1cac70f967fcb2fd1efdc980a72a499fbd8b175f900817ebd3a
    role: context
  - path: history/records/inorganic-sulfur-disproportionation-assay/2026-12-10T133841Z-assay-microbio-curation-ae506b.yaml
    sha256: 9a06bfdd35048de4ee7610350246c7c3d2328b632fd2e2ce6444e5ae78313b06
    role: context
  - path: history/records/inorganic-sulfur-disproportionation-assay/2026-12-10T141318Z-assay-microbio-curation-15b4e5.yaml
    sha256: 0083f75da9067c581eec0470b29eac2e1e9ccf87c72bbf2e33f1c18b9977bd82
    role: context
  - path: history/records/isothermal-microcalorimetry-tam-growth-assay/2026-12-10T133853Z-assay-microbio-curation-2ddd4d.yaml
    sha256: 46f5048c2daf63ac4a6929fc3663590392b81ffc1b96b3cc0d64f18096d8c012
    role: context
  - path: history/records/isothermal-microcalorimetry-tam-growth-assay/2026-12-10T141328Z-assay-microbio-curation-1bb6aa.yaml
    sha256: b0f3320bef40ba5ee3262f6a8dae824e1b15e4b6833e0cb8885ce514ea2998fb
    role: context
  - path: history/records/l-asparaginase-phenol-red-plate-assay/2026-12-10T133906Z-assay-microbio-curation-f2625a.yaml
    sha256: 46fc0d69cd74f185dd270e4d1c8ddfa96effd163b59e955fb45abb7855110ac6
    role: context
  - path: history/records/l-asparaginase-phenol-red-plate-assay/2026-12-10T141337Z-assay-microbio-curation-7b6605.yaml
    sha256: fd3d432bcc0a571c55f180668101e7f747b1e1f3fbc357839dd1fe1d6459bb08
    role: context
  - path: history/records/maldi-tof-blood-culture-identification-assay/2026-12-10T133920Z-assay-microbio-curation-305cf2.yaml
    sha256: af92a0d5b24379978bf977f6ec08b1ae5959fe62332eabfe07f1756f368db264
    role: context
  - path: history/records/maldi-tof-blood-culture-identification-assay/2026-12-10T141346Z-assay-microbio-curation-262af9.yaml
    sha256: 6c0d5d0a0451753f6b4b2c04f773f289249f7ce6b8ab64b5afb98d867c3e519d
    role: context
  - path: history/records/mbec-calgary-peg-biofilm-assay/2026-12-10T133934Z-assay-microbio-curation-3f1201.yaml
    sha256: 55c2abdf78fdda49c300738bc0748b7432b33d9cb6ed0a4047064a07caa223ef
    role: context
  - path: history/records/mbec-calgary-peg-biofilm-assay/2026-12-10T141355Z-assay-microbio-curation-df4234.yaml
    sha256: 7fad112b04a94bfec6f621d39801bc77699deab5db2342c280a4f3a4d0de3800
    role: context
  - path: history/records/mcim-ecim-carbapenemase-inactivation-assay/2026-12-10T133946Z-assay-microbio-curation-6e2e97.yaml
    sha256: 5e3d69cee5cb509d24ab158e925a564918891f7cd4d08a256252e8fd6625b61c
    role: context
  - path: history/records/mcim-ecim-carbapenemase-inactivation-assay/2026-12-10T141411Z-assay-microbio-curation-a6d78f.yaml
    sha256: 04bbb3a897120ed00cdbbc6f85b77f6328fb9fb61a5283433d418db6d179bed2
    role: context
  - path: history/records/natural-competence-transformation-frequency-assay/2026-12-10T133958Z-assay-microbio-curation-d7f253.yaml
    sha256: 96acbc47b5440b36f30d2592c41ed728d02724d5b166898305a47bc6b224df01
    role: context
  - path: history/records/natural-competence-transformation-frequency-assay/2026-12-10T141420Z-assay-microbio-curation-ca8f13.yaml
    sha256: a58a1b5c670d5ef419aed01e41b1d8767cf5bb7e738923053c9f3b91bc835c77
    role: context
  - path: history/records/nitrocefin-ampc-betalactamase-kinetic-assay/2026-12-10T134012Z-assay-microbio-curation-a738c3.yaml
    sha256: 0f51efeed37a3498042c13acfdc2d947732327e9d23e3985496caf0ab28ea91e
    role: context
  - path: history/records/nitrocefin-ampc-betalactamase-kinetic-assay/2026-12-10T141430Z-assay-microbio-curation-4d47d6.yaml
    sha256: 9b785e82d7d4e32ad0310feefa0ecc97432bb3a4cee671b69425f2f70770a5fa
    role: context
  - path: history/records/novobiocin-disk-susceptibility-assay/2026-12-10T134025Z-assay-microbio-curation-b4d1ac.yaml
    sha256: 8e2cc72ebdf671c5e86320127b95a69e2a0163db855ca24d6cdb0aeba5fd2fec
    role: context
  - path: history/records/novobiocin-disk-susceptibility-assay/2026-12-10T141439Z-assay-microbio-curation-677d44.yaml
    sha256: ca9f418d64745a8c3a5457d8ea97942c356cb9712dda4620c9b648ad290e3bdb
    role: context
  - path: history/records/o129-vibriostatic-disk-susceptibility-assay/2026-12-10T134037Z-assay-microbio-curation-19c0a4.yaml
    sha256: dd89b46f8104b5866f8d9f7e3a30a9d4f6c35dd9658bc246a52479ff2c246202
    role: context
  - path: history/records/o129-vibriostatic-disk-susceptibility-assay/2026-12-10T141448Z-assay-microbio-curation-cf9407.yaml
    sha256: 25d71ece84f8bd4214da629c144095224072f024352154a593495c40c9dcfd34
    role: context
  - path: history/records/optochin-disk-susceptibility-assay/2026-12-10T134049Z-assay-microbio-curation-52bbfc.yaml
    sha256: 8ffca7ed4d18deb06f62e8b84bb10e7e341465508262437443843efa18c35c61
    role: context
  - path: history/records/optochin-disk-susceptibility-assay/2026-12-10T141458Z-assay-microbio-curation-bc43bd.yaml
    sha256: 633a4c19398d45c10f56f2e6f5543f18bdd4e1e412db8d8338fc07647ac2fc76
    role: context
  - path: history/records/phage-adsorption-rate-kinetics-assay/2026-12-10T134101Z-assay-microbio-curation-78fc07.yaml
    sha256: 741e79ccf758142fe7ef982d0dadec04a084ae1be79b67313b6a808df551e3c3
    role: context
  - path: history/records/phage-adsorption-rate-kinetics-assay/2026-12-10T141509Z-assay-microbio-curation-8d53c5.yaml
    sha256: af3cbec4e03b086a8bf9007d5f11d3534d15a31e3686f8fb2160ec2262270bbe
    role: context
  - path: history/records/phage-one-step-growth-burst-size-assay/2026-12-10T134112Z-assay-microbio-curation-7743d8.yaml
    sha256: 27e8d51b198ae4b17ed1f87440dedde47dab97b313467fcdd7b6d4475515ab87
    role: context
  - path: history/records/phage-one-step-growth-burst-size-assay/2026-12-10T141518Z-assay-microbio-curation-5c4f73.yaml
    sha256: 37520d855e467d54eaf8d5870dc2f5770f764819cd63dbcfdf24aee51cd051b5
    role: context
  - path: history/records/phb-crotonic-acid-uv-235nm-assay/2026-12-10T134123Z-assay-microbio-curation-4e6fef.yaml
    sha256: 6de2a1784b7068147d758feb36efc690ca5d67993037c14d01a610bf5b0496ff
    role: context
  - path: history/records/phb-crotonic-acid-uv-235nm-assay/2026-12-10T141528Z-assay-microbio-curation-46cdfa.yaml
    sha256: 6bd541bd13c988d3484b30137f6b3670313d1b33b78bc3e5f6aa6778785d49a6
    role: context
  - path: history/records/pnpp-acid-phosphatase-colorimetric-assay/2026-12-10T134136Z-assay-microbio-curation-83f71b.yaml
    sha256: 9b94026bce5354059c4e0bad1e9d3518a731f70311111ce8fc7fa1b558a678e9
    role: context
  - path: history/records/pnpp-acid-phosphatase-colorimetric-assay/2026-12-10T141537Z-assay-microbio-curation-c40064.yaml
    sha256: 8fee017848dfcfde8080c84e6d88686108a69258cb0672266c173e604120a9f4
    role: context
  - path: history/records/pseudomonas-pyocyanin-chloroform-extraction-assay/2026-12-10T134148Z-assay-microbio-curation-5c5078.yaml
    sha256: f37f921fcc3ef052ea7c941734b06a9cb06d0a6f77c391f07c03f36c04ec5a22
    role: context
  - path: history/records/pseudomonas-pyocyanin-chloroform-extraction-assay/2026-12-10T141547Z-assay-microbio-curation-cb55e0.yaml
    sha256: 2bb441046677dbeacee9e18a7fdc22cdda741f57c1ebee6ea31b7ba2d4dfdb7f
    role: context
  - path: history/records/respiratory-quinone-hplc-chemotaxonomy-assay/2026-12-10T134207Z-assay-microbio-curation-afafae.yaml
    sha256: 61c497530b978f16cd7d5b70fcafa1f3ee6e80a8ae0f58bc8b7503b46b008fd7
    role: context
  - path: history/records/respiratory-quinone-hplc-chemotaxonomy-assay/2026-12-10T141556Z-assay-microbio-curation-5588af.yaml
    sha256: 48a9c26cbcbb05a1f89d76df426534d759a67688be3bbc8b25c745cb8ac31d8d
    role: context
  - path: history/records/simulated-gastric-intestinal-acid-bile-survival-assay/2026-12-10T134218Z-assay-microbio-curation-84158f.yaml
    sha256: eada0469fbdc72b382c5b6dbacb0472330f1ed3a0602d3ce8648fe5658eb9f03
    role: context
  - path: history/records/simulated-gastric-intestinal-acid-bile-survival-assay/2026-12-10T141606Z-assay-microbio-curation-027170.yaml
    sha256: 07bbeb1abb969c743857491bcc67efc73964bb98b982abfc4d5be334a4531656
    role: context
  - path: history/records/sodium-phytate-cobalt-chloride-phytase-assay/2026-12-10T134230Z-assay-microbio-curation-4ccc4e.yaml
    sha256: dde8866554952968db49cbae9fdc49003da20aeb3445be39583a8400b09c2e5f
    role: context
  - path: history/records/sodium-phytate-cobalt-chloride-phytase-assay/2026-12-10T141614Z-assay-microbio-curation-811834.yaml
    sha256: d9a7ea592198f767a9cded7093add9b9345861be6f108edf461e53a71b5f8f1e
    role: context
  - path: history/records/sole-nitrogen-source-minimal-growth-assay/2026-12-10T134242Z-assay-microbio-curation-a83891.yaml
    sha256: effa4e608887cf08dc2387bbd6a156e7041f416e400b829463ba7449e13fd73f
    role: context
  - path: history/records/sole-nitrogen-source-minimal-growth-assay/2026-12-10T141623Z-assay-microbio-curation-2f74a5.yaml
    sha256: b4aaa175de05315ffccb3ee027761b239636e88b9fc4f0e2038aefa1b675e1c5
    role: context
  - path: history/records/subsurface-agar-stab-twitching-motility-assay/2026-12-10T134253Z-assay-microbio-curation-46090d.yaml
    sha256: 8dbf4e42a7fbb9903fbd6c88a909ab8eddbeff126ed8a82c7c59f86775d617bf
    role: context
  - path: history/records/subsurface-agar-stab-twitching-motility-assay/2026-12-10T141632Z-assay-microbio-curation-c718f1.yaml
    sha256: de89dc1b246774d300010e39638ea8e68ac78b2271992d89161ca9a39360e7a0
    role: context
  - path: history/records/sulfate-reduction-srb-batch-assay/2026-12-10T134305Z-assay-microbio-curation-42cbe6.yaml
    sha256: 20fecd11208259b7df9b9a1b5e48fcd2d82ecd01a345e742d05eac7f256dacce
    role: context
  - path: history/records/sulfate-reduction-srb-batch-assay/2026-12-10T141640Z-assay-microbio-curation-f7c877.yaml
    sha256: c96a482c7da9f4c437e5f29437059cef352f0727d9e1b0c45f70a60a2d06f5c4
    role: context
  - path: history/records/surface-desiccation-survival-cfu-assay/2026-12-10T134317Z-assay-microbio-curation-5da9a6.yaml
    sha256: a2fca5b41abb190c373bae3c257d0ebbf527071a06a9c0fc60e34660cf5059a9
    role: context
  - path: history/records/surface-desiccation-survival-cfu-assay/2026-12-10T141649Z-assay-microbio-curation-005dd3.yaml
    sha256: 0e3a00ddc23fd1bb776925cbbbddabebb78b71fb5d472f499d4694a94d194805
    role: context
  - path: history/records/tellurite-enzymatic-reduction-500nm-assay/2026-12-10T134329Z-assay-microbio-curation-4af157.yaml
    sha256: 417a0b5b14cfe5cbe361ba16427730511473aa3c5e29c1b1f673844729dba257
    role: context
  - path: history/records/tellurite-enzymatic-reduction-500nm-assay/2026-12-10T141658Z-assay-microbio-curation-79a126.yaml
    sha256: a9d7d6c1f81d5ab48ce8f09fcae3398027ddc52f3ca880f4ae2d7bd615fbb3bc
    role: context
  - path: history/records/tween-80-calcium-opacity-lipase-assay/2026-12-10T134339Z-assay-microbio-curation-169019.yaml
    sha256: d8eff6be811321b58f7802de6a3aed69f190ff26fcb6cd3024f8c833d45c83da
    role: context
  - path: history/records/tween-80-calcium-opacity-lipase-assay/2026-12-10T141708Z-assay-microbio-curation-64f70a.yaml
    sha256: 7a83371c6ec1a058a60aca14531048c062255994cfefb3b598957c8005f13709
    role: context
  - path: history/records/wet-heat-spore-d-value-inactivation-assay/2026-12-10T134349Z-assay-microbio-curation-09138e.yaml
    sha256: 80a8003eee381bd4d61b7028e103f3d8980633f6c0a31a385ad3594e8f4d72c6
    role: context
  - path: history/records/wet-heat-spore-d-value-inactivation-assay/2026-12-10T141718Z-assay-microbio-curation-b61b71.yaml
    sha256: d6a781a32b49569d632fae0000444ac9c7b0cb4b901e58dc6d9dd8388e60e43e
    role: context
  - path: src/assaymech/cli.py
    sha256: 4f7ce9ad2b92e6365c1e3f14c400d7674a077261cec806c958475a2c84f0723a
    role: context
  - path: src/assaymech/schema/assaymech.yaml
    sha256: 6c460886731a10e803c2143a04930d9c3791b722f083d243395a918dbf8f3d85
    role: context
  - path: src/assaymech/seed_audit.py
    sha256: f38349ac4a04b2feef893ab14c570538427e4233b5e8df7ea93315700c1197ea
    role: context
  - path: src/assaymech/validate.py
    sha256: 547afc5693ea2de8367d27ca18f84f6748272c12378d45d5f98c1881601f6944
    role: context
  - path: tests/test_seed_evidence.py
    sha256: a30746b331c78b7231130cbb649064cd35bb5f555f335fac5f5f9980d5ee62da
    role: context
scope:
  description: All 61 newly added Wave 2 operational microbiology characterization
    assay records plus all 93 rows of the expanded bounded METPO role inventory at
    commit 2d93b4f, audited together with all 60 Wave 2 primary JATS XML sources,
    source projections, append-only history sidecars, and updated seed_audit.py /
    test_seed_evidence.py gates.
  selection: All 61 Wave 2 data/assays/*.yaml records added between commits 3e3e42a
    and 2d93b4f plus /rows/0 through /rows/92 in curation/metpo-role-inventory.json
    at commit 2d93b4f.
  coverage: full
  population_size: 154
  reviewed_target_ids:
  - AssayMech:abts-spectrophotometric-laccase-assay
  - AssayMech:acc-deaminase-dnph-colorimetric-assay
  - AssayMech:acetylene-block-n2o-denitrification-assay
  - AssayMech:adler-capillary-chemotaxis-assay
  - AssayMech:aerobic-methanotrophy-headspace-gc-assay
  - AssayMech:ahl-chromobacterium-cv026-biosensor-assay
  - AssayMech:arginine-dihydrolase-mineral-oil-assay
  - AssayMech:autoaggregation-spectrophotometric-assay
  - AssayMech:auxotrophy-minimal-medium-rescue-assay
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  - AssayMech:bacteriocin-cfs-agar-well-diffusion-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  - AssayMech:bile-esculin-azide-agar-assay
  - AssayMech:birchwood-xylan-congo-red-xylanase-assay
  - AssayMech:candida-serum-germ-tube-assay
  - AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay
  - AssayMech:clark-electrode-oxygen-respiration-assay
  - AssayMech:colloidal-chitin-lugols-chitinase-assay
  - AssayMech:congo-red-rdar-colony-biofilm-assay
  - AssayMech:dapi-epifluorescence-total-cell-count-assay
  - AssayMech:dna-gc-content-hplc-nucleoside-assay
  - AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay
  - AssayMech:endospore-germination-od600-kinetics-assay
  - AssayMech:eps-phenol-sulfuric-microplate-assay
  - AssayMech:esbl-combination-disk-confirmation-assay
  - AssayMech:etest-gradient-strip-mic-assay
  - AssayMech:fame-midi-gc-chemotaxonomy-assay
  - AssayMech:filter-mating-conjugation-frequency-assay
  - AssayMech:flow-cytometry-pi-viability-assay
  - AssayMech:ftir-biotyper-whole-cell-typing-assay
  - AssayMech:gravimetric-dry-cell-weight-od600-assay
  - AssayMech:hungate-roll-tube-anaerobic-isolation-assay
  - AssayMech:hydrocarbon-degradation-2-6-dcpip-assay
  - AssayMech:hydrogenotrophic-methanogenesis-gc-assay
  - AssayMech:hypermucoviscosity-string-test-assay
  - AssayMech:inorganic-sulfur-disproportionation-assay
  - AssayMech:isothermal-microcalorimetry-tam-growth-assay
  - AssayMech:l-asparaginase-phenol-red-plate-assay
  - AssayMech:maldi-tof-blood-culture-identification-assay
  - AssayMech:mbec-calgary-peg-biofilm-assay
  - AssayMech:mcim-ecim-carbapenemase-inactivation-assay
  - AssayMech:natural-competence-transformation-frequency-assay
  - AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay
  - AssayMech:novobiocin-disk-susceptibility-assay
  - AssayMech:o129-vibriostatic-disk-susceptibility-assay
  - AssayMech:optochin-disk-susceptibility-assay
  - AssayMech:phage-adsorption-rate-kinetics-assay
  - AssayMech:phage-one-step-growth-burst-size-assay
  - AssayMech:phb-crotonic-acid-uv-235nm-assay
  - AssayMech:pnpp-acid-phosphatase-colorimetric-assay
  - AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay
  - AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay
  - AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay
  - AssayMech:sodium-phytate-cobalt-chloride-phytase-assay
  - AssayMech:sole-nitrogen-source-minimal-growth-assay
  - AssayMech:subsurface-agar-stab-twitching-motility-assay
  - AssayMech:sulfate-reduction-srb-batch-assay
  - AssayMech:surface-desiccation-survival-cfu-assay
  - AssayMech:tellurite-enzymatic-reduction-500nm-assay
  - AssayMech:tween-80-calcium-opacity-lipase-assay
  - AssayMech:wet-heat-spore-d-value-inactivation-assay
  - selection:METPO:1000127
  - selection:METPO:1000429
  - selection:METPO:1000430
  - selection:METPO:1000431
  - selection:METPO:1000432
  - selection:METPO:1000531
  - selection:METPO:1000532
  - selection:METPO:1000533
  - selection:METPO:1000601
  - selection:METPO:1000613
  - selection:METPO:1000629
  - selection:METPO:1000631
  - selection:METPO:1000666
  - selection:METPO:1000697
  - selection:METPO:1000698
  - selection:METPO:1000699
  - selection:METPO:1000700
  - selection:METPO:1000701
  - selection:METPO:1000702
  - selection:METPO:1000703
  - selection:METPO:1000801
  - selection:METPO:1000802
  - selection:METPO:1000806
  - selection:METPO:1000844
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1005001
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
  - selection:METPO:1005038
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
  - selection:METPO:2000002
  - selection:METPO:2000003
  - selection:METPO:2000004
  - selection:METPO:2000005
  - selection:METPO:2000006
  - selection:METPO:2000007
  - selection:METPO:2000008
  - selection:METPO:2000009
  - selection:METPO:2000010
  - selection:METPO:2000011
  - selection:METPO:2000012
  - selection:METPO:2000013
  - selection:METPO:2000014
  - selection:METPO:2000016
  - selection:METPO:2000017
  - selection:METPO:2000018
  - selection:METPO:2000019
  - selection:METPO:2000049
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000200
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  - selection:METPO:2000601
  exclusions:
  - target: Nine initial seed records and 78 Wave 1 microbiology operational assays
    reason: Previously reviewed in 20261109T025518Z-independent-initial-assay-seed
      and 20261210T074202Z-independent-microbio-assay-cohort; verified byte-exact
      unchanged in Wave 2.
  - target: Unselected upstream METPO terms and CMMMech records
    reason: The review denominator is the 61-assay Wave 2 microbiology cohort and
      93-row bounded METPO inventory; all 61 Wave 2 microbiology records carry explicit
      cmmmech research gaps.
targets:
- target_id: AssayMech:abts-spectrophotometric-laccase-assay
  path: data/assays/abts-spectrophotometric-laccase-assay.yaml
  label: ABTS 420 nm spectrophotometric laccase oxidation assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/abts-spectrophotometric-laccase-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:acc-deaminase-dnph-colorimetric-assay
  path: data/assays/acc-deaminase-dnph-colorimetric-assay.yaml
  label: Dworkin-Foster ACC sole-nitrogen DNPH 540 nm ACC deaminase colorimetric assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/acc-deaminase-dnph-colorimetric-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:acetylene-block-n2o-denitrification-assay
  path: data/assays/acetylene-block-n2o-denitrification-assay.yaml
  label: Acetylene-inhibition (C2H2 block) headspace GC N2O potential denitrification
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/acetylene-block-n2o-denitrification-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:adler-capillary-chemotaxis-assay
  path: data/assays/adler-capillary-chemotaxis-assay.yaml
  label: Modified Adler 1-uL capillary bacterial chemotaxis CFU assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/adler-capillary-chemotaxis-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:aerobic-methanotrophy-headspace-gc-assay
  path: data/assays/aerobic-methanotrophy-headspace-gc-assay.yaml
  label: Nitrate mineral salts (NMS) serum-bottle headspace GC-FID methane-oxidation
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/aerobic-methanotrophy-headspace-gc-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:ahl-chromobacterium-cv026-biosensor-assay
  path: data/assays/ahl-chromobacterium-cv026-biosensor-assay.yaml
  label: Chromobacterium violaceum CV026 parallel-streak AHL quorum-sensing biosensor
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/ahl-chromobacterium-cv026-biosensor-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:arginine-dihydrolase-mineral-oil-assay
  path: data/assays/arginine-dihydrolase-mineral-oil-assay.yaml
  label: Mineral-oil-overlaid arginine dihydrolase tube assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/arginine-dihydrolase-mineral-oil-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:autoaggregation-spectrophotometric-assay
  path: data/assays/autoaggregation-spectrophotometric-assay.yaml
  label: Spectrophotometric 2-hour PBS suspension microbial auto-aggregation assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/autoaggregation-spectrophotometric-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:auxotrophy-minimal-medium-rescue-assay
  path: data/assays/auxotrophy-minimal-medium-rescue-assay.yaml
  label: 96-well M9 minimal-medium nutrient-omission and growth-factor rescue auxotrophy
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/auxotrophy-minimal-medium-rescue-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  path: data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml
  label: Acetone-methanol extraction reversed-phase HPLC-DAD bacteriochlorophyll and
    carotenoid assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:bacteriocin-cfs-agar-well-diffusion-assay
  path: data/assays/bacteriocin-cfs-agar-well-diffusion-assay.yaml
  label: pH-neutralized, heat- and catalase-treated CFS agar well-diffusion bacteriocin
    screening assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/bacteriocin-cfs-agar-well-diffusion-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:batch-ammonia-oxidation-nitrification-assay
  path: data/assays/batch-ammonia-oxidation-nitrification-assay.yaml
  label: Batch freshwater-medium Griess/indophenol ammonia-oxidation (nitrification)
    kinetic assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/batch-ammonia-oxidation-nitrification-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:bile-esculin-azide-agar-assay
  path: data/assays/bile-esculin-azide-agar-assay.yaml
  label: Bile Esculin Azide (BEA) selective-differential agar assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/bile-esculin-azide-agar-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:birchwood-xylan-congo-red-xylanase-assay
  path: data/assays/birchwood-xylan-congo-red-xylanase-assay.yaml
  label: Birchwood xylan Congo-red agar xylanase clearance plate assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/birchwood-xylan-congo-red-xylanase-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:candida-serum-germ-tube-assay
  path: data/assays/candida-serum-germ-tube-assay.yaml
  label: Fetal bovine serum Candida germ tube microscopy assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/candida-serum-germ-tube-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay
  path: data/assays/chemolithotrophic-sulfur-oxidation-ic-assay.yaml
  label: Ion-chromatography sulfate production and acidification chemolithotrophic
    sulfur-oxidation assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/chemolithotrophic-sulfur-oxidation-ic-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:clark-electrode-oxygen-respiration-assay
  path: data/assays/clark-electrode-oxygen-respiration-assay.yaml
  label: Hansatech Clark-type polarographic oxygraph microbial oxygen-respiration
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/clark-electrode-oxygen-respiration-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:colloidal-chitin-lugols-chitinase-assay
  path: data/assays/colloidal-chitin-lugols-chitinase-assay.yaml
  label: Colloidal chitin agar Lugol's iodine chitinase hydrolysis plate assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/colloidal-chitin-lugols-chitinase-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:congo-red-rdar-colony-biofilm-assay
  path: data/assays/congo-red-rdar-colony-biofilm-assay.yaml
  label: Salt-free Congo red and Coomassie blue rdar colony biofilm morphotype assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/congo-red-rdar-colony-biofilm-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:dapi-epifluorescence-total-cell-count-assay
  path: data/assays/dapi-epifluorescence-total-cell-count-assay.yaml
  label: Formaldehyde-fixed 0.2 um polycarbonate filter DAPI epifluorescence microbial
    count assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/dapi-epifluorescence-total-cell-count-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:dna-gc-content-hplc-nucleoside-assay
  path: data/assays/dna-gc-content-hplc-nucleoside-assay.yaml
  label: Nuclease P1 digestion reversed-phase HPLC-UV (270 nm) genomic DNA G+C content
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/dna-gc-content-hplc-nucleoside-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay
  path: data/assays/egg-yolk-mcclung-toabe-lecithinase-assay.yaml
  label: McClung-Toabe egg yolk agar lecithinase plate assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/egg-yolk-mcclung-toabe-lecithinase-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:endospore-germination-od600-kinetics-assay
  path: data/assays/endospore-germination-od600-kinetics-assay.yaml
  label: 96-well microplate heat-activated endospore L-alanine germination OD600 reduction
    kinetics assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/endospore-germination-od600-kinetics-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:eps-phenol-sulfuric-microplate-assay
  path: data/assays/eps-phenol-sulfuric-microplate-assay.yaml
  label: Ethanol-precipitated exopolysaccharide (EPS) phenol-sulfuric acid 490 nm
    microplate assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/eps-phenol-sulfuric-microplate-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:esbl-combination-disk-confirmation-assay
  path: data/assays/esbl-combination-disk-confirmation-assay.yaml
  label: CLSI cephalosporin-clavulanate combination disk ESBL confirmation assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/esbl-combination-disk-confirmation-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:etest-gradient-strip-mic-assay
  path: data/assays/etest-gradient-strip-mic-assay.yaml
  label: ETEST antimicrobial gradient-diffusion strip MIC assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/etest-gradient-strip-mic-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:fame-midi-gc-chemotaxonomy-assay
  path: data/assays/fame-midi-gc-chemotaxonomy-assay.yaml
  label: MIDI Sherlock cellular fatty acid methyl ester (FAME) GC chemotaxonomy assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/fame-midi-gc-chemotaxonomy-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:filter-mating-conjugation-frequency-assay
  path: data/assays/filter-mating-conjugation-frequency-assay.yaml
  label: 0.22-um membrane filter-mating bacterial plasmid conjugation frequency assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/filter-mating-conjugation-frequency-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:flow-cytometry-pi-viability-assay
  path: data/assays/flow-cytometry-pi-viability-assay.yaml
  label: Propidium iodide (35 uM) single-dye flow cytometry microbial membrane-integrity
    viability assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/flow-cytometry-pi-viability-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:ftir-biotyper-whole-cell-typing-assay
  path: data/assays/ftir-biotyper-whole-cell-typing-assay.yaml
  label: Bruker IR Biotyper transmission FTIR whole-cell bacterial strain-typing assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/ftir-biotyper-whole-cell-typing-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:gravimetric-dry-cell-weight-od600-assay
  path: data/assays/gravimetric-dry-cell-weight-od600-assay.yaml
  label: Oven-dried gravimetric dry cell weight (DCW) and OD600 biomass calibration
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/gravimetric-dry-cell-weight-od600-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:hungate-roll-tube-anaerobic-isolation-assay
  path: data/assays/hungate-roll-tube-anaerobic-isolation-assay.yaml
  label: Hungate roll-tube strict-anaerobic colony isolation assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/hungate-roll-tube-anaerobic-isolation-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:hydrocarbon-degradation-2-6-dcpip-assay
  path: data/assays/hydrocarbon-degradation-2-6-dcpip-assay.yaml
  label: Bushnell-Haas 2,6-DCPIP 609 nm redox-indicator hydrocarbon-degradation screening
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/hydrocarbon-degradation-2-6-dcpip-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:hydrogenotrophic-methanogenesis-gc-assay
  path: data/assays/hydrogenotrophic-methanogenesis-gc-assay.yaml
  label: Headspace GC-TCD hydrogenotrophic methanogenesis (CH4 production rate) serum-bottle
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/hydrogenotrophic-methanogenesis-gc-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:hypermucoviscosity-string-test-assay
  path: data/assays/hypermucoviscosity-string-test-assay.yaml
  label: Colony loop-stretch hypermucoviscosity string test assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/hypermucoviscosity-string-test-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:inorganic-sulfur-disproportionation-assay
  path: data/assays/inorganic-sulfur-disproportionation-assay.yaml
  label: Anaerobic ferrihydrite-scavenged ion-chromatography and ferrozine inorganic
    sulfur disproportionation assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/inorganic-sulfur-disproportionation-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:isothermal-microcalorimetry-tam-growth-assay
  path: data/assays/isothermal-microcalorimetry-tam-growth-assay.yaml
  label: TAM III 48-channel isothermal batch microcalorimetry microbial growth and
    susceptibility assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/isothermal-microcalorimetry-tam-growth-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:l-asparaginase-phenol-red-plate-assay
  path: data/assays/l-asparaginase-phenol-red-plate-assay.yaml
  label: Phenol-red Czapek-Dox L-asparaginase agar plate screening assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/l-asparaginase-phenol-red-plate-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:maldi-tof-blood-culture-identification-assay
  path: data/assays/maldi-tof-blood-culture-identification-assay.yaml
  label: Direct-from-blood-culture MALDI-TOF MS microbial protein-fingerprint identification
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/maldi-tof-blood-culture-identification-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:mbec-calgary-peg-biofilm-assay
  path: data/assays/mbec-calgary-peg-biofilm-assay.yaml
  label: Calgary Biofilm Device (96-peg lid) Minimum Biofilm Eradication Concentration
    (MBEC) assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/mbec-calgary-peg-biofilm-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:mcim-ecim-carbapenemase-inactivation-assay
  path: data/assays/mcim-ecim-carbapenemase-inactivation-assay.yaml
  label: Modified and EDTA-modified carbapenem inactivation method (mCIM/eCIM) assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/mcim-ecim-carbapenemase-inactivation-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:natural-competence-transformation-frequency-assay
  path: data/assays/natural-competence-transformation-frequency-assay.yaml
  label: Inducible-competence genomic-DNA natural transformation frequency CFU assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/natural-competence-transformation-frequency-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay
  path: data/assays/nitrocefin-ampc-betalactamase-kinetic-assay.yaml
  label: Cell-free nitrocefin 490 nm recombinant AmpC beta-lactamase inhibition kinetic
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/nitrocefin-ampc-betalactamase-kinetic-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:novobiocin-disk-susceptibility-assay
  path: data/assays/novobiocin-disk-susceptibility-assay.yaml
  label: 5 ug novobiocin disk diffusion susceptibility assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/novobiocin-disk-susceptibility-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:o129-vibriostatic-disk-susceptibility-assay
  path: data/assays/o129-vibriostatic-disk-susceptibility-assay.yaml
  label: Vibriostatic agent O/129 (10 ug and 150 ug) susceptibility assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/o129-vibriostatic-disk-susceptibility-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:optochin-disk-susceptibility-assay
  path: data/assays/optochin-disk-susceptibility-assay.yaml
  label: Optochin disk susceptibility blood-agar identification assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/optochin-disk-susceptibility-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:phage-adsorption-rate-kinetics-assay
  path: data/assays/phage-adsorption-rate-kinetics-assay.yaml
  label: Chloramphenicol-arrested bacteriophage adsorption rate constant (k) and endpoint
    kinetics assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/phage-adsorption-rate-kinetics-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:phage-one-step-growth-burst-size-assay
  path: data/assays/phage-one-step-growth-burst-size-assay.yaml
  label: Bacteriophage one-step growth curve latent-period and burst-size plaque assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/phage-one-step-growth-burst-size-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:phb-crotonic-acid-uv-235nm-assay
  path: data/assays/phb-crotonic-acid-uv-235nm-assay.yaml
  label: Sodium-hypochlorite extraction crotonic acid 235 nm UV polyhydroxybutyrate
    (PHB) assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/phb-crotonic-acid-uv-235nm-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:pnpp-acid-phosphatase-colorimetric-assay
  path: data/assays/pnpp-acid-phosphatase-colorimetric-assay.yaml
  label: p-Nitrophenyl phosphate (pNPP) 405 nm acid phosphatase colorimetric assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/pnpp-acid-phosphatase-colorimetric-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay
  path: data/assays/pseudomonas-pyocyanin-chloroform-extraction-assay.yaml
  label: Chloroform and 0.2 N HCl pyocyanin 520 nm spectrophotometric extraction assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/pseudomonas-pyocyanin-chloroform-extraction-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay
  path: data/assays/respiratory-quinone-hplc-chemotaxonomy-assay.yaml
  label: Reversed-phase HPLC-DAD (275 nm) respiratory quinone chemotaxonomy assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/respiratory-quinone-hplc-chemotaxonomy-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay
  path: data/assays/simulated-gastric-intestinal-acid-bile-survival-assay.yaml
  label: Simulated gastric fluid (pH 2.5 pepsin) and intestinal fluid (3% ox-gall
    pancreatin) CFU survival assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/simulated-gastric-intestinal-acid-bile-survival-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:sodium-phytate-cobalt-chloride-phytase-assay
  path: data/assays/sodium-phytate-cobalt-chloride-phytase-assay.yaml
  label: Modified Chalmers sodium-phytate cobalt-chloride counterstain phytase plate
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/sodium-phytate-cobalt-chloride-phytase-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:sole-nitrogen-source-minimal-growth-assay
  path: data/assays/sole-nitrogen-source-minimal-growth-assay.yaml
  label: Defined minimal-medium OD600 sole-nitrogen-source utilization growth-rate
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/sole-nitrogen-source-minimal-growth-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:subsurface-agar-stab-twitching-motility-assay
  path: data/assays/subsurface-agar-stab-twitching-motility-assay.yaml
  label: Subsurface 1% LB agar-plastic stab crystal-violet twitching motility assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/subsurface-agar-stab-twitching-motility-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:sulfate-reduction-srb-batch-assay
  path: data/assays/sulfate-reduction-srb-batch-assay.yaml
  label: Anaerobic batch turbidimetric-sulfate and methylene-blue-sulfide sulfate-reduction
    (SRB) assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/sulfate-reduction-srb-batch-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:surface-desiccation-survival-cfu-assay
  path: data/assays/surface-desiccation-survival-cfu-assay.yaml
  label: Controlled 31% RH glass-coverslip long-term bacterial desiccation survival
    CFU assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/surface-desiccation-survival-cfu-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:tellurite-enzymatic-reduction-500nm-assay
  path: data/assays/tellurite-enzymatic-reduction-500nm-assay.yaml
  label: Cell-free extract NADH/NADPH-dependent potassium tellurite (K2TeO3) 500 nm
    reduction assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/tellurite-enzymatic-reduction-500nm-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:tween-80-calcium-opacity-lipase-assay
  path: data/assays/tween-80-calcium-opacity-lipase-assay.yaml
  label: Tween 80 calcium-chloride agar opacity lipase/esterase assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/tween-80-calcium-opacity-lipase-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:wet-heat-spore-d-value-inactivation-assay
  path: data/assays/wet-heat-spore-d-value-inactivation-assay.yaml
  label: Thermostatic water-bath thermal-death-tube wet-heat spore D-value and z-value
    inactivation assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/wet-heat-spore-d-value-inactivation-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: selection:METPO:1000127
  path: curation/metpo-role-inventory.json
  selector: /rows/0
  label: GC content
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000429
  path: curation/metpo-role-inventory.json
  selector: /rows/1
  label: GC low
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000430
  path: curation/metpo-role-inventory.json
  selector: /rows/2
  label: GC mid1
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000431
  path: curation/metpo-role-inventory.json
  selector: /rows/3
  label: GC mid2
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000432
  path: curation/metpo-role-inventory.json
  selector: /rows/4
  label: GC high
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000531
  path: curation/metpo-role-inventory.json
  selector: /rows/5
  label: pH phenotype with numerical limits
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000532
  path: curation/metpo-role-inventory.json
  selector: /rows/6
  label: salinity phenotype with numerical limits
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000533
  path: curation/metpo-role-inventory.json
  selector: /rows/7
  label: temperature phenotype with numerical limits
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000601
  path: curation/metpo-role-inventory.json
  selector: /rows/8
  label: oxygen preference
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000613
  path: curation/metpo-role-inventory.json
  selector: /rows/9
  label: temperature preference
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000629
  path: curation/metpo-role-inventory.json
  selector: /rows/10
  label: halophily preference
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000631
  path: curation/metpo-role-inventory.json
  selector: /rows/11
  label: trophic type
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000666
  path: curation/metpo-role-inventory.json
  selector: /rows/12
  label: cell shape
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000697
  path: curation/metpo-role-inventory.json
  selector: /rows/13
  label: gram stain
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000698
  path: curation/metpo-role-inventory.json
  selector: /rows/14
  label: gram positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000699
  path: curation/metpo-role-inventory.json
  selector: /rows/15
  label: gram negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000700
  path: curation/metpo-role-inventory.json
  selector: /rows/16
  label: gram variable
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000701
  path: curation/metpo-role-inventory.json
  selector: /rows/17
  label: motility
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000702
  path: curation/metpo-role-inventory.json
  selector: /rows/18
  label: motile
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000703
  path: curation/metpo-role-inventory.json
  selector: /rows/19
  label: non motile
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000801
  path: curation/metpo-role-inventory.json
  selector: /rows/20
  label: Aerobic respiration
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000802
  path: curation/metpo-role-inventory.json
  selector: /rows/21
  label: Anaerobic respiration
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000806
  path: curation/metpo-role-inventory.json
  selector: /rows/22
  label: Disproportionation
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000844
  path: curation/metpo-role-inventory.json
  selector: /rows/23
  label: Methanogenesis
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000870
  path: curation/metpo-role-inventory.json
  selector: /rows/24
  label: sporulation
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000871
  path: curation/metpo-role-inventory.json
  selector: /rows/25
  label: spore forming
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000872
  path: curation/metpo-role-inventory.json
  selector: /rows/26
  label: non-spore forming
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000881
  path: curation/metpo-role-inventory.json
  selector: /rows/27
  label: cell length
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000882
  path: curation/metpo-role-inventory.json
  selector: /rows/28
  label: cell width
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1003000
  path: curation/metpo-role-inventory.json
  selector: /rows/29
  label: pH growth preference
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1003021
  path: curation/metpo-role-inventory.json
  selector: /rows/30
  label: pigmentation
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005001
  path: curation/metpo-role-inventory.json
  selector: /rows/31
  label: nitrification
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005010
  path: curation/metpo-role-inventory.json
  selector: /rows/32
  label: indole test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005011
  path: curation/metpo-role-inventory.json
  selector: /rows/33
  label: indole test positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005012
  path: curation/metpo-role-inventory.json
  selector: /rows/34
  label: indole test negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005013
  path: curation/metpo-role-inventory.json
  selector: /rows/35
  label: methyl red test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005014
  path: curation/metpo-role-inventory.json
  selector: /rows/36
  label: methyl red test positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005015
  path: curation/metpo-role-inventory.json
  selector: /rows/37
  label: methyl red test negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005016
  path: curation/metpo-role-inventory.json
  selector: /rows/38
  label: Voges-Proskauer test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005017
  path: curation/metpo-role-inventory.json
  selector: /rows/39
  label: Voges-Proskauer test positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005018
  path: curation/metpo-role-inventory.json
  selector: /rows/40
  label: Voges-Proskauer test negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005025
  path: curation/metpo-role-inventory.json
  selector: /rows/41
  label: hemolysis
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005026
  path: curation/metpo-role-inventory.json
  selector: /rows/42
  label: hemolytic
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005027
  path: curation/metpo-role-inventory.json
  selector: /rows/43
  label: non-hemolytic
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005038
  path: curation/metpo-role-inventory.json
  selector: /rows/44
  label: denitrification
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005039
  path: curation/metpo-role-inventory.json
  selector: /rows/45
  label: nitrogen fixation
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007005
  path: curation/metpo-role-inventory.json
  selector: /rows/46
  label: flagellar arrangement
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007062
  path: curation/metpo-role-inventory.json
  selector: /rows/47
  label: colony morphology
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007070
  path: curation/metpo-role-inventory.json
  selector: /rows/48
  label: pressure tolerance
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007072
  path: curation/metpo-role-inventory.json
  selector: /rows/49
  label: radiation tolerance
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007073
  path: curation/metpo-role-inventory.json
  selector: /rows/50
  label: osmotic tolerance
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007074
  path: curation/metpo-role-inventory.json
  selector: /rows/51
  label: metal tolerance
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007076
  path: curation/metpo-role-inventory.json
  selector: /rows/52
  label: capsule presence
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007077
  path: curation/metpo-role-inventory.json
  selector: /rows/53
  label: biofilm formation capability
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007080
  path: curation/metpo-role-inventory.json
  selector: /rows/54
  label: catalase test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007081
  path: curation/metpo-role-inventory.json
  selector: /rows/55
  label: oxidase test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007082
  path: curation/metpo-role-inventory.json
  selector: /rows/56
  label: urease test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007083
  path: curation/metpo-role-inventory.json
  selector: /rows/57
  label: catalase positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007084
  path: curation/metpo-role-inventory.json
  selector: /rows/58
  label: catalase negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007085
  path: curation/metpo-role-inventory.json
  selector: /rows/59
  label: oxidase positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007086
  path: curation/metpo-role-inventory.json
  selector: /rows/60
  label: oxidase negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007087
  path: curation/metpo-role-inventory.json
  selector: /rows/61
  label: urease positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007088
  path: curation/metpo-role-inventory.json
  selector: /rows/62
  label: urease negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007089
  path: curation/metpo-role-inventory.json
  selector: /rows/63
  label: coagulase activity
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007090
  path: curation/metpo-role-inventory.json
  selector: /rows/64
  label: coagulase positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007091
  path: curation/metpo-role-inventory.json
  selector: /rows/65
  label: coagulase negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007092
  path: curation/metpo-role-inventory.json
  selector: /rows/66
  label: xerophilic phenotype
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000002
  path: curation/metpo-role-inventory.json
  selector: /rows/67
  label: assimilates
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000003
  path: curation/metpo-role-inventory.json
  selector: /rows/68
  label: builds acid from
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000004
  path: curation/metpo-role-inventory.json
  selector: /rows/69
  label: builds base from
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000005
  path: curation/metpo-role-inventory.json
  selector: /rows/70
  label: builds gas from
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000006
  path: curation/metpo-role-inventory.json
  selector: /rows/71
  label: uses as carbon source
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000007
  path: curation/metpo-role-inventory.json
  selector: /rows/72
  label: degrades
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000008
  path: curation/metpo-role-inventory.json
  selector: /rows/73
  label: uses as electron acceptor
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000009
  path: curation/metpo-role-inventory.json
  selector: /rows/74
  label: uses as electron donor
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000010
  path: curation/metpo-role-inventory.json
  selector: /rows/75
  label: uses as energy source
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000011
  path: curation/metpo-role-inventory.json
  selector: /rows/76
  label: ferments
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000012
  path: curation/metpo-role-inventory.json
  selector: /rows/77
  label: uses for growth
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000013
  path: curation/metpo-role-inventory.json
  selector: /rows/78
  label: hydrolyzes
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000014
  path: curation/metpo-role-inventory.json
  selector: /rows/79
  label: uses as nitrogen source
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000016
  path: curation/metpo-role-inventory.json
  selector: /rows/80
  label: oxidizes
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000017
  path: curation/metpo-role-inventory.json
  selector: /rows/81
  label: reduces
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000018
  path: curation/metpo-role-inventory.json
  selector: /rows/82
  label: requires for growth
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000019
  path: curation/metpo-role-inventory.json
  selector: /rows/83
  label: uses for respiration
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000049
  path: curation/metpo-role-inventory.json
  selector: /rows/84
  label: uses for anaerobic growth
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000064
  path: curation/metpo-role-inventory.json
  selector: /rows/85
  label: tolerates
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000065
  path: curation/metpo-role-inventory.json
  selector: /rows/86
  label: does not tolerate
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000200
  path: curation/metpo-role-inventory.json
  selector: /rows/87
  label: disproportionates
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000202
  path: curation/metpo-role-inventory.json
  selector: /rows/88
  label: produces
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000210
  path: curation/metpo-role-inventory.json
  selector: /rows/89
  label: accumulates
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000302
  path: curation/metpo-role-inventory.json
  selector: /rows/90
  label: shows activity of
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000517
  path: curation/metpo-role-inventory.json
  selector: /rows/91
  label: grows in
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000601
  path: curation/metpo-role-inventory.json
  selector: /rows/92
  label: denitrifies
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
  summary: ruff passed, assaymech validate passed 148 records, seed_audit returned
    148/93/122/4, pytest 299 passed and 3 skipped.
  target_ids:
  - AssayMech:abts-spectrophotometric-laccase-assay
  - AssayMech:acc-deaminase-dnph-colorimetric-assay
  - AssayMech:acetylene-block-n2o-denitrification-assay
  - AssayMech:adler-capillary-chemotaxis-assay
  - AssayMech:aerobic-methanotrophy-headspace-gc-assay
  - AssayMech:ahl-chromobacterium-cv026-biosensor-assay
  - AssayMech:arginine-dihydrolase-mineral-oil-assay
  - AssayMech:autoaggregation-spectrophotometric-assay
  - AssayMech:auxotrophy-minimal-medium-rescue-assay
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  - AssayMech:bacteriocin-cfs-agar-well-diffusion-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  - AssayMech:bile-esculin-azide-agar-assay
  - AssayMech:birchwood-xylan-congo-red-xylanase-assay
  - AssayMech:candida-serum-germ-tube-assay
  - AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay
  - AssayMech:clark-electrode-oxygen-respiration-assay
  - AssayMech:colloidal-chitin-lugols-chitinase-assay
  - AssayMech:congo-red-rdar-colony-biofilm-assay
  - AssayMech:dapi-epifluorescence-total-cell-count-assay
  - AssayMech:dna-gc-content-hplc-nucleoside-assay
  - AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay
  - AssayMech:endospore-germination-od600-kinetics-assay
  - AssayMech:eps-phenol-sulfuric-microplate-assay
  - AssayMech:esbl-combination-disk-confirmation-assay
  - AssayMech:etest-gradient-strip-mic-assay
  - AssayMech:fame-midi-gc-chemotaxonomy-assay
  - AssayMech:filter-mating-conjugation-frequency-assay
  - AssayMech:flow-cytometry-pi-viability-assay
  - AssayMech:ftir-biotyper-whole-cell-typing-assay
  - AssayMech:gravimetric-dry-cell-weight-od600-assay
  - AssayMech:hungate-roll-tube-anaerobic-isolation-assay
  - AssayMech:hydrocarbon-degradation-2-6-dcpip-assay
  - AssayMech:hydrogenotrophic-methanogenesis-gc-assay
  - AssayMech:hypermucoviscosity-string-test-assay
  - AssayMech:inorganic-sulfur-disproportionation-assay
  - AssayMech:isothermal-microcalorimetry-tam-growth-assay
  - AssayMech:l-asparaginase-phenol-red-plate-assay
  - AssayMech:maldi-tof-blood-culture-identification-assay
  - AssayMech:mbec-calgary-peg-biofilm-assay
  - AssayMech:mcim-ecim-carbapenemase-inactivation-assay
  - AssayMech:natural-competence-transformation-frequency-assay
  - AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay
  - AssayMech:novobiocin-disk-susceptibility-assay
  - AssayMech:o129-vibriostatic-disk-susceptibility-assay
  - AssayMech:optochin-disk-susceptibility-assay
  - AssayMech:phage-adsorption-rate-kinetics-assay
  - AssayMech:phage-one-step-growth-burst-size-assay
  - AssayMech:phb-crotonic-acid-uv-235nm-assay
  - AssayMech:pnpp-acid-phosphatase-colorimetric-assay
  - AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay
  - AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay
  - AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay
  - AssayMech:sodium-phytate-cobalt-chloride-phytase-assay
  - AssayMech:sole-nitrogen-source-minimal-growth-assay
  - AssayMech:subsurface-agar-stab-twitching-motility-assay
  - AssayMech:sulfate-reduction-srb-batch-assay
  - AssayMech:surface-desiccation-survival-cfu-assay
  - AssayMech:tellurite-enzymatic-reduction-500nm-assay
  - AssayMech:tween-80-calcium-opacity-lipase-assay
  - AssayMech:wet-heat-spore-d-value-inactivation-assay
  - selection:METPO:1000127
  - selection:METPO:1000429
  - selection:METPO:1000430
  - selection:METPO:1000431
  - selection:METPO:1000432
  - selection:METPO:1000531
  - selection:METPO:1000532
  - selection:METPO:1000533
  - selection:METPO:1000601
  - selection:METPO:1000613
  - selection:METPO:1000629
  - selection:METPO:1000631
  - selection:METPO:1000666
  - selection:METPO:1000697
  - selection:METPO:1000698
  - selection:METPO:1000699
  - selection:METPO:1000700
  - selection:METPO:1000701
  - selection:METPO:1000702
  - selection:METPO:1000703
  - selection:METPO:1000801
  - selection:METPO:1000802
  - selection:METPO:1000806
  - selection:METPO:1000844
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1005001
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
  - selection:METPO:1005038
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
  - selection:METPO:2000002
  - selection:METPO:2000003
  - selection:METPO:2000004
  - selection:METPO:2000005
  - selection:METPO:2000006
  - selection:METPO:2000007
  - selection:METPO:2000008
  - selection:METPO:2000009
  - selection:METPO:2000010
  - selection:METPO:2000011
  - selection:METPO:2000012
  - selection:METPO:2000013
  - selection:METPO:2000014
  - selection:METPO:2000016
  - selection:METPO:2000017
  - selection:METPO:2000018
  - selection:METPO:2000019
  - selection:METPO:2000049
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000200
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  - selection:METPO:2000601
  evidence_ids:
  - native-gate-2d93b4f
- check_id: just-check-vendored
  name: Governed vendored artifact sync verification
  status: passed
  required: true
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  summary: All 22 governed artifacts matched the pinned claw revision.
  target_ids:
  - AssayMech:abts-spectrophotometric-laccase-assay
  - AssayMech:acc-deaminase-dnph-colorimetric-assay
  - AssayMech:acetylene-block-n2o-denitrification-assay
  - AssayMech:adler-capillary-chemotaxis-assay
  - AssayMech:aerobic-methanotrophy-headspace-gc-assay
  - AssayMech:ahl-chromobacterium-cv026-biosensor-assay
  - AssayMech:arginine-dihydrolase-mineral-oil-assay
  - AssayMech:autoaggregation-spectrophotometric-assay
  - AssayMech:auxotrophy-minimal-medium-rescue-assay
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  - AssayMech:bacteriocin-cfs-agar-well-diffusion-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  - AssayMech:bile-esculin-azide-agar-assay
  - AssayMech:birchwood-xylan-congo-red-xylanase-assay
  - AssayMech:candida-serum-germ-tube-assay
  - AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay
  - AssayMech:clark-electrode-oxygen-respiration-assay
  - AssayMech:colloidal-chitin-lugols-chitinase-assay
  - AssayMech:congo-red-rdar-colony-biofilm-assay
  - AssayMech:dapi-epifluorescence-total-cell-count-assay
  - AssayMech:dna-gc-content-hplc-nucleoside-assay
  - AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay
  - AssayMech:endospore-germination-od600-kinetics-assay
  - AssayMech:eps-phenol-sulfuric-microplate-assay
  - AssayMech:esbl-combination-disk-confirmation-assay
  - AssayMech:etest-gradient-strip-mic-assay
  - AssayMech:fame-midi-gc-chemotaxonomy-assay
  - AssayMech:filter-mating-conjugation-frequency-assay
  - AssayMech:flow-cytometry-pi-viability-assay
  - AssayMech:ftir-biotyper-whole-cell-typing-assay
  - AssayMech:gravimetric-dry-cell-weight-od600-assay
  - AssayMech:hungate-roll-tube-anaerobic-isolation-assay
  - AssayMech:hydrocarbon-degradation-2-6-dcpip-assay
  - AssayMech:hydrogenotrophic-methanogenesis-gc-assay
  - AssayMech:hypermucoviscosity-string-test-assay
  - AssayMech:inorganic-sulfur-disproportionation-assay
  - AssayMech:isothermal-microcalorimetry-tam-growth-assay
  - AssayMech:l-asparaginase-phenol-red-plate-assay
  - AssayMech:maldi-tof-blood-culture-identification-assay
  - AssayMech:mbec-calgary-peg-biofilm-assay
  - AssayMech:mcim-ecim-carbapenemase-inactivation-assay
  - AssayMech:natural-competence-transformation-frequency-assay
  - AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay
  - AssayMech:novobiocin-disk-susceptibility-assay
  - AssayMech:o129-vibriostatic-disk-susceptibility-assay
  - AssayMech:optochin-disk-susceptibility-assay
  - AssayMech:phage-adsorption-rate-kinetics-assay
  - AssayMech:phage-one-step-growth-burst-size-assay
  - AssayMech:phb-crotonic-acid-uv-235nm-assay
  - AssayMech:pnpp-acid-phosphatase-colorimetric-assay
  - AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay
  - AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay
  - AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay
  - AssayMech:sodium-phytate-cobalt-chloride-phytase-assay
  - AssayMech:sole-nitrogen-source-minimal-growth-assay
  - AssayMech:subsurface-agar-stab-twitching-motility-assay
  - AssayMech:sulfate-reduction-srb-batch-assay
  - AssayMech:surface-desiccation-survival-cfu-assay
  - AssayMech:tellurite-enzymatic-reduction-500nm-assay
  - AssayMech:tween-80-calcium-opacity-lipase-assay
  - AssayMech:wet-heat-spore-d-value-inactivation-assay
  - selection:METPO:1000127
  - selection:METPO:1000429
  - selection:METPO:1000430
  - selection:METPO:1000431
  - selection:METPO:1000432
  - selection:METPO:1000531
  - selection:METPO:1000532
  - selection:METPO:1000533
  - selection:METPO:1000601
  - selection:METPO:1000613
  - selection:METPO:1000629
  - selection:METPO:1000631
  - selection:METPO:1000666
  - selection:METPO:1000697
  - selection:METPO:1000698
  - selection:METPO:1000699
  - selection:METPO:1000700
  - selection:METPO:1000701
  - selection:METPO:1000702
  - selection:METPO:1000703
  - selection:METPO:1000801
  - selection:METPO:1000802
  - selection:METPO:1000806
  - selection:METPO:1000844
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1005001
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
  - selection:METPO:1005038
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
  - selection:METPO:2000002
  - selection:METPO:2000003
  - selection:METPO:2000004
  - selection:METPO:2000005
  - selection:METPO:2000006
  - selection:METPO:2000007
  - selection:METPO:2000008
  - selection:METPO:2000009
  - selection:METPO:2000010
  - selection:METPO:2000011
  - selection:METPO:2000012
  - selection:METPO:2000013
  - selection:METPO:2000014
  - selection:METPO:2000016
  - selection:METPO:2000017
  - selection:METPO:2000018
  - selection:METPO:2000019
  - selection:METPO:2000049
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000200
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  - selection:METPO:2000601
  evidence_ids:
  - vendored-and-template-gates-2d93b4f
- check_id: just-check-template
  name: Template decisions and workflow profile validation
  status: passed
  required: true
  command: just check-template
  exit_code: 0
  expected_exit_code: 0
  summary: Template status=current and inert workflow profile valid.
  target_ids:
  - AssayMech:abts-spectrophotometric-laccase-assay
  - AssayMech:acc-deaminase-dnph-colorimetric-assay
  - AssayMech:acetylene-block-n2o-denitrification-assay
  - AssayMech:adler-capillary-chemotaxis-assay
  - AssayMech:aerobic-methanotrophy-headspace-gc-assay
  - AssayMech:ahl-chromobacterium-cv026-biosensor-assay
  - AssayMech:arginine-dihydrolase-mineral-oil-assay
  - AssayMech:autoaggregation-spectrophotometric-assay
  - AssayMech:auxotrophy-minimal-medium-rescue-assay
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  - AssayMech:bacteriocin-cfs-agar-well-diffusion-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  - AssayMech:bile-esculin-azide-agar-assay
  - AssayMech:birchwood-xylan-congo-red-xylanase-assay
  - AssayMech:candida-serum-germ-tube-assay
  - AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay
  - AssayMech:clark-electrode-oxygen-respiration-assay
  - AssayMech:colloidal-chitin-lugols-chitinase-assay
  - AssayMech:congo-red-rdar-colony-biofilm-assay
  - AssayMech:dapi-epifluorescence-total-cell-count-assay
  - AssayMech:dna-gc-content-hplc-nucleoside-assay
  - AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay
  - AssayMech:endospore-germination-od600-kinetics-assay
  - AssayMech:eps-phenol-sulfuric-microplate-assay
  - AssayMech:esbl-combination-disk-confirmation-assay
  - AssayMech:etest-gradient-strip-mic-assay
  - AssayMech:fame-midi-gc-chemotaxonomy-assay
  - AssayMech:filter-mating-conjugation-frequency-assay
  - AssayMech:flow-cytometry-pi-viability-assay
  - AssayMech:ftir-biotyper-whole-cell-typing-assay
  - AssayMech:gravimetric-dry-cell-weight-od600-assay
  - AssayMech:hungate-roll-tube-anaerobic-isolation-assay
  - AssayMech:hydrocarbon-degradation-2-6-dcpip-assay
  - AssayMech:hydrogenotrophic-methanogenesis-gc-assay
  - AssayMech:hypermucoviscosity-string-test-assay
  - AssayMech:inorganic-sulfur-disproportionation-assay
  - AssayMech:isothermal-microcalorimetry-tam-growth-assay
  - AssayMech:l-asparaginase-phenol-red-plate-assay
  - AssayMech:maldi-tof-blood-culture-identification-assay
  - AssayMech:mbec-calgary-peg-biofilm-assay
  - AssayMech:mcim-ecim-carbapenemase-inactivation-assay
  - AssayMech:natural-competence-transformation-frequency-assay
  - AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay
  - AssayMech:novobiocin-disk-susceptibility-assay
  - AssayMech:o129-vibriostatic-disk-susceptibility-assay
  - AssayMech:optochin-disk-susceptibility-assay
  - AssayMech:phage-adsorption-rate-kinetics-assay
  - AssayMech:phage-one-step-growth-burst-size-assay
  - AssayMech:phb-crotonic-acid-uv-235nm-assay
  - AssayMech:pnpp-acid-phosphatase-colorimetric-assay
  - AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay
  - AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay
  - AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay
  - AssayMech:sodium-phytate-cobalt-chloride-phytase-assay
  - AssayMech:sole-nitrogen-source-minimal-growth-assay
  - AssayMech:subsurface-agar-stab-twitching-motility-assay
  - AssayMech:sulfate-reduction-srb-batch-assay
  - AssayMech:surface-desiccation-survival-cfu-assay
  - AssayMech:tellurite-enzymatic-reduction-500nm-assay
  - AssayMech:tween-80-calcium-opacity-lipase-assay
  - AssayMech:wet-heat-spore-d-value-inactivation-assay
  - selection:METPO:1000127
  - selection:METPO:1000429
  - selection:METPO:1000430
  - selection:METPO:1000431
  - selection:METPO:1000432
  - selection:METPO:1000531
  - selection:METPO:1000532
  - selection:METPO:1000533
  - selection:METPO:1000601
  - selection:METPO:1000613
  - selection:METPO:1000629
  - selection:METPO:1000631
  - selection:METPO:1000666
  - selection:METPO:1000697
  - selection:METPO:1000698
  - selection:METPO:1000699
  - selection:METPO:1000700
  - selection:METPO:1000701
  - selection:METPO:1000702
  - selection:METPO:1000703
  - selection:METPO:1000801
  - selection:METPO:1000802
  - selection:METPO:1000806
  - selection:METPO:1000844
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1005001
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
  - selection:METPO:1005038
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
  - selection:METPO:2000002
  - selection:METPO:2000003
  - selection:METPO:2000004
  - selection:METPO:2000005
  - selection:METPO:2000006
  - selection:METPO:2000007
  - selection:METPO:2000008
  - selection:METPO:2000009
  - selection:METPO:2000010
  - selection:METPO:2000011
  - selection:METPO:2000012
  - selection:METPO:2000013
  - selection:METPO:2000014
  - selection:METPO:2000016
  - selection:METPO:2000017
  - selection:METPO:2000018
  - selection:METPO:2000019
  - selection:METPO:2000049
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000200
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  - selection:METPO:2000601
  evidence_ids:
  - vendored-and-template-gates-2d93b4f
- check_id: site-build-and-check
  name: Static catalogue build and integrity verification
  status: passed
  required: true
  command: just build-site && just check-site
  exit_code: 0
  expected_exit_code: 0
  summary: Built 149 pages for 148 assay records with valid bound file hashes and
    local links/fragments.
  target_ids:
  - AssayMech:abts-spectrophotometric-laccase-assay
  - AssayMech:acc-deaminase-dnph-colorimetric-assay
  - AssayMech:acetylene-block-n2o-denitrification-assay
  - AssayMech:adler-capillary-chemotaxis-assay
  - AssayMech:aerobic-methanotrophy-headspace-gc-assay
  - AssayMech:ahl-chromobacterium-cv026-biosensor-assay
  - AssayMech:arginine-dihydrolase-mineral-oil-assay
  - AssayMech:autoaggregation-spectrophotometric-assay
  - AssayMech:auxotrophy-minimal-medium-rescue-assay
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  - AssayMech:bacteriocin-cfs-agar-well-diffusion-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  - AssayMech:bile-esculin-azide-agar-assay
  - AssayMech:birchwood-xylan-congo-red-xylanase-assay
  - AssayMech:candida-serum-germ-tube-assay
  - AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay
  - AssayMech:clark-electrode-oxygen-respiration-assay
  - AssayMech:colloidal-chitin-lugols-chitinase-assay
  - AssayMech:congo-red-rdar-colony-biofilm-assay
  - AssayMech:dapi-epifluorescence-total-cell-count-assay
  - AssayMech:dna-gc-content-hplc-nucleoside-assay
  - AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay
  - AssayMech:endospore-germination-od600-kinetics-assay
  - AssayMech:eps-phenol-sulfuric-microplate-assay
  - AssayMech:esbl-combination-disk-confirmation-assay
  - AssayMech:etest-gradient-strip-mic-assay
  - AssayMech:fame-midi-gc-chemotaxonomy-assay
  - AssayMech:filter-mating-conjugation-frequency-assay
  - AssayMech:flow-cytometry-pi-viability-assay
  - AssayMech:ftir-biotyper-whole-cell-typing-assay
  - AssayMech:gravimetric-dry-cell-weight-od600-assay
  - AssayMech:hungate-roll-tube-anaerobic-isolation-assay
  - AssayMech:hydrocarbon-degradation-2-6-dcpip-assay
  - AssayMech:hydrogenotrophic-methanogenesis-gc-assay
  - AssayMech:hypermucoviscosity-string-test-assay
  - AssayMech:inorganic-sulfur-disproportionation-assay
  - AssayMech:isothermal-microcalorimetry-tam-growth-assay
  - AssayMech:l-asparaginase-phenol-red-plate-assay
  - AssayMech:maldi-tof-blood-culture-identification-assay
  - AssayMech:mbec-calgary-peg-biofilm-assay
  - AssayMech:mcim-ecim-carbapenemase-inactivation-assay
  - AssayMech:natural-competence-transformation-frequency-assay
  - AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay
  - AssayMech:novobiocin-disk-susceptibility-assay
  - AssayMech:o129-vibriostatic-disk-susceptibility-assay
  - AssayMech:optochin-disk-susceptibility-assay
  - AssayMech:phage-adsorption-rate-kinetics-assay
  - AssayMech:phage-one-step-growth-burst-size-assay
  - AssayMech:phb-crotonic-acid-uv-235nm-assay
  - AssayMech:pnpp-acid-phosphatase-colorimetric-assay
  - AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay
  - AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay
  - AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay
  - AssayMech:sodium-phytate-cobalt-chloride-phytase-assay
  - AssayMech:sole-nitrogen-source-minimal-growth-assay
  - AssayMech:subsurface-agar-stab-twitching-motility-assay
  - AssayMech:sulfate-reduction-srb-batch-assay
  - AssayMech:surface-desiccation-survival-cfu-assay
  - AssayMech:tellurite-enzymatic-reduction-500nm-assay
  - AssayMech:tween-80-calcium-opacity-lipase-assay
  - AssayMech:wet-heat-spore-d-value-inactivation-assay
  evidence_ids:
  - site-build-check-2d93b4f
evidence:
- evidence_id: src-agrawal-2014-pmc4327755
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4327755/
  locator: PMCID PMC4327755; DOI 10.1007/s13205-014-0198-9; projection curation/sources/agrawal-2014-pmc4327755.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC4327755, 197614 bytes, license
    CC-BY-2.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/agrawal-2014-pmc4327755.json.
  snapshot_sha256: b9d75f2e5b61e3422cb79d7320c459dd9c904a34c328d17371b142b9d6eb9b05
- evidence_id: src-aja-macaya-2026-pmc13556242
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13556242/
  locator: PMCID PMC13556242; DOI 10.1128/jcm.00340-26; projection curation/sources/aja-macaya-2026-pmc13556242.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13556242, 130002 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/aja-macaya-2026-pmc13556242.json.
  snapshot_sha256: 87569acb6ae41867b2d8da6f75a27dce702ebfd196e2e3b9bac3c8994158f789
- evidence_id: src-allard-massicotte-2016-pmc5137498
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5137498/
  locator: PMCID PMC5137498; DOI 10.1128/mBio.01664-16; projection curation/sources/allard-massicotte-2016-pmc5137498.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC5137498, 146789 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/allard-massicotte-2016-pmc5137498.json.
  snapshot_sha256: a6868e07f60b6a5b3dfc9065ea94a4245d6a9edb721d08e272529bc855068506
- evidence_id: src-antunes-2011-pmc3148234
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3148234/
  locator: PMCID PMC3148234; DOI 10.1371/journal.pone.0022674; projection curation/sources/antunes-2011-pmc3148234.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC3148234, 109348 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/antunes-2011-pmc3148234.json.
  snapshot_sha256: b0b0734c2b6955f6b8e459c7f59a9834fcc729b587db55df46e2655069b49e8d
- evidence_id: src-asare-2026-pmc13780331
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13780331/
  locator: PMCID PMC13780331; DOI 10.1128/aem.00824-26; projection curation/sources/asare-2026-pmc13780331.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13780331, 146171 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/asare-2026-pmc13780331.json.
  snapshot_sha256: 985afd4586ec666fb8352f1b6662558f66a376cfc7ae20676928722f8560d0f1
- evidence_id: src-barnshaw-2025-pmc12607626
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12607626/
  locator: PMCID PMC12607626; DOI 10.1128/mbio.02521-25; projection curation/sources/barnshaw-2025-pmc12607626.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12607626, 208513 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/barnshaw-2025-pmc12607626.json.
  snapshot_sha256: 4d84427d13bdb565c00bfab07e0aba80017ce8028f363ccfd91c98f7de569600
- evidence_id: src-butarelli-2026-pmc12911358
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12911358/
  locator: PMCID PMC12911358; DOI 10.1128/msystems.01311-25; projection curation/sources/butarelli-2026-pmc12911358.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12911358, 170449 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/butarelli-2026-pmc12911358.json.
  snapshot_sha256: e21e64886ad4f00bebcfe66352b876e34b91504948db5386b05534ae8f883fc7
- evidence_id: src-chen-2023-pmc10443036
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/
  locator: PMCID PMC10443036; DOI 10.1021/acssynbio.3c00237; projection curation/sources/chen-2023-pmc10443036.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC10443036, 96937 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/chen-2023-pmc10443036.json.
  snapshot_sha256: 795cdba83950905d7f5745efa6e20fe953ab4ea72b4790704ff9476836201e3d
- evidence_id: src-chhibber-2013-pmc3572146
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3572146/
  locator: PMCID PMC3572146; DOI 10.1371/journal.pone.0056022; projection curation/sources/chhibber-2013-pmc3572146.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC3572146, 110178 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/chhibber-2013-pmc3572146.json.
  snapshot_sha256: ae0f0065ed5336080ed57f29b8e37ce42cee3747826352098c5f5dde16adceba
- evidence_id: src-chung-2021-pmc8600724
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC8600724/
  locator: PMCID PMC8600724; DOI 10.1186/s12864-021-08162-4; projection curation/sources/chung-2021-pmc8600724.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC8600724, 196104 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/chung-2021-pmc8600724.json.
  snapshot_sha256: 275f3647ec5fc96cc97b73f1f44cd827acc5cb574e507fd2b0cfe4f77380d654
- evidence_id: src-cui-2026-pmc13609358
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13609358/
  locator: PMCID PMC13609358; DOI 10.3390/microorganisms14091916; projection curation/sources/cui-2026-pmc13609358.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13609358, 155393 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/cui-2026-pmc13609358.json.
  snapshot_sha256: 2e3d024687ba1f37e30ac02d8ec2500ce8a8202cfa72542ec3a455f437588d04
- evidence_id: src-de-almeida-afonso-2025-pmc12290674
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12290674/
  locator: PMCID PMC12290674; DOI 10.1021/acsomega.4c10512; projection curation/sources/de-almeida-afonso-2025-pmc12290674.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12290674, 106800 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/de-almeida-afonso-2025-pmc12290674.json.
  snapshot_sha256: 7d92e64521eb208defcffbed0fa75debe760159c6290cbbe1dd25fe6414cd405
- evidence_id: src-deng-2025-pmc12502750
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12502750/
  locator: PMCID PMC12502750; DOI 10.1128/spectrum.02117-25; projection curation/sources/deng-2025-pmc12502750.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12502750, 103589 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/deng-2025-pmc12502750.json.
  snapshot_sha256: 4b6c71245d1de76bb25446954b0349636eeb36a6d15f5536abb305b3e7e6cd39
- evidence_id: src-di-luca-2019-pmc6958376
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6958376/
  locator: PMCID PMC6958376; DOI 10.3390/jof5040103; projection curation/sources/di-luca-2019-pmc6958376.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC6958376, 128808 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/di-luca-2019-pmc6958376.json.
  snapshot_sha256: ec077f02d1bc27b25284537b46518f74cf5339f92f446cba59a28b782a86a0cd
- evidence_id: src-dieltjens-2020-pmc6952394
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6952394/
  locator: PMCID PMC6952394; DOI 10.1038/s41467-019-13660-x; projection curation/sources/dieltjens-2020-pmc6952394.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC6952394, 155326 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/dieltjens-2020-pmc6952394.json.
  snapshot_sha256: 815b0abbf01d7ff183efd99a659ab9f4de38df7f7346c6b3828d91be139cb915
- evidence_id: src-emerson-2007-pmc1930151
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC1930151/
  locator: PMCID PMC1930151; DOI 10.1371/journal.pone.0000667; projection curation/sources/emerson-2007-pmc1930151.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC1930151, 104764 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/emerson-2007-pmc1930151.json.
  snapshot_sha256: b5cada4851250ab425164d10dcc01d3d891a05e68d97d8c41522e76c3d6bbd61
- evidence_id: src-evelyn-2021-pmc8221884
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC8221884/
  locator: PMCID PMC8221884; DOI 10.1155/2021/5594362; projection curation/sources/evelyn-2021-pmc8221884.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC8221884, 74705 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/evelyn-2021-pmc8221884.json.
  snapshot_sha256: e3c7aa65aef28ee4398549492e7ecbb55a9bf448c10ba462b1278beb90ce9b45
- evidence_id: src-gao-2026-pmc13556211
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13556211/
  locator: PMCID PMC13556211; DOI 10.1128/mbio.01316-26; projection curation/sources/gao-2026-pmc13556211.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13556211, 121460 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/gao-2026-pmc13556211.json.
  snapshot_sha256: b0c88be22691743baa15017773d86ae41bc09eb20ba81b972b6b54cfea04f513
- evidence_id: src-garcia-2026-pmc13040789
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13040789/
  locator: PMCID PMC13040789; DOI 10.3389/fmicb.2026.1782430; projection curation/sources/garcia-2026-pmc13040789.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13040789, 158321 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/garcia-2026-pmc13040789.json.
  snapshot_sha256: c73283059cd0cadf2e7979be15a24414298e875ba1626ad909a231bf89d4d788
- evidence_id: src-halo-2026-pmc13754142
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13754142/
  locator: PMCID PMC13754142; DOI 10.1371/journal.pone.0360553; projection curation/sources/halo-2026-pmc13754142.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13754142, 184746 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/halo-2026-pmc13754142.json.
  snapshot_sha256: 4679529ba2e255508eb2541d517232bfecb8480f7a4f6446f5c803e2fe61be7f
- evidence_id: src-huynh-2015-pmc4382158
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4382158/
  locator: PMCID PMC4382158; DOI 10.1371/journal.pone.0121565; projection curation/sources/huynh-2015-pmc4382158.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC4382158, 68239 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/huynh-2015-pmc4382158.json.
  snapshot_sha256: 5a610ace7f12cd470fd129b7c45a216ad0936f2977c366811f2210085999757b
- evidence_id: src-la-scola-2009-pmc2777307
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2777307/
  locator: PMCID PMC2777307; DOI 10.1371/journal.pone.0008041; projection curation/sources/la-scola-2009-pmc2777307.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC2777307, 95921 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/la-scola-2009-pmc2777307.json.
  snapshot_sha256: bc9d3017661299afe9f9a9dada7782355ab43b9b4a9b32171ac4dd5a7956b11d
- evidence_id: src-larkin-2017-pmc5404565
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5404565/
  locator: PMCID PMC5404565; DOI 10.1128/AAC.02396-16; projection curation/sources/larkin-2017-pmc5404565.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC5404565, 151393 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/larkin-2017-pmc5404565.json.
  snapshot_sha256: a5aef14e5b14dcaf85a2d8b9d10f1aa526b557e795b016f854f5ab49a8a9a38a
- evidence_id: src-lehtovirta-morley-2016-pmc4830249
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4830249/
  locator: PMCID PMC4830249; DOI 10.1093/femsec/fiw057; projection curation/sources/lehtovirta-morley-2016-pmc4830249.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC4830249, 103987 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/lehtovirta-morley-2016-pmc4830249.json.
  snapshot_sha256: a2ecd14200f315dd0b4b2001013c675faf5947ba55a0090a23b6bcde39fd51ba
- evidence_id: src-lin-2026-pmc13196923
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13196923/
  locator: PMCID PMC13196923; DOI 10.1371/journal.pone.0350088; projection curation/sources/lin-2026-pmc13196923.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13196923, 121107 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/lin-2026-pmc13196923.json.
  snapshot_sha256: 15b007777e1964cfd7a8080c71e565cf26ecdfee9495c9be4d7522932fced9e1
- evidence_id: src-lo-scrudato-2012-pmc3380833
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3380833/
  locator: PMCID PMC3380833; DOI 10.1371/journal.pgen.1002778; projection curation/sources/lo-scrudato-2012-pmc3380833.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC3380833, 197623 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/lo-scrudato-2012-pmc3380833.json.
  snapshot_sha256: 8671e0686de01720215ec9d5022026284788ae5a90eaac4442952c6f01fc33bd
- evidence_id: src-mahfouz-2026-pmc13451190
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13451190/
  locator: PMCID PMC13451190; DOI 10.1038/s41598-026-64238-9; projection curation/sources/mahfouz-2026-pmc13451190.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13451190, 165829 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/mahfouz-2026-pmc13451190.json.
  snapshot_sha256: a435f8d3114bdb297e85f6033560aff5681bc8b7b20adf04a9cd430a5be65987
- evidence_id: src-mailhot-2026-pmc13523501
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13523501/
  locator: PMCID PMC13523501; DOI 10.1021/acscentsci.6c00396; projection curation/sources/mailhot-2026-pmc13523501.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13523501, 167449 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/mailhot-2026-pmc13523501.json.
  snapshot_sha256: d931c602d1add7ac8a74d5c0bcc4a44e61f095638fc3d0fc6cea4aa2c67dd84b
- evidence_id: src-martins-2026-pmc13824110
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13824110/
  locator: PMCID PMC13824110; DOI 10.1007/s42770-026-02153-x; projection curation/sources/martins-2026-pmc13824110.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13824110, 113702 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/martins-2026-pmc13824110.json.
  snapshot_sha256: 451fa46904cac8a1a53d2dea11d815443c80ef3b0a92888e07167cf7f2958cef
- evidence_id: src-massip-2024-pmc11441990
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC11441990/
  locator: PMCID PMC11441990; DOI 10.1093/jac/dkae271; projection curation/sources/massip-2024-pmc11441990.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC11441990, 101916 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/massip-2024-pmc11441990.json.
  snapshot_sha256: 92a21a6ad349f5b9b28b1fec34b1c091e4418b029c204d6475c74714997500da
- evidence_id: src-mohammadikouchesfahani-2019-pmc6848837
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6848837/
  locator: PMCID PMC6848837; DOI 10.1002/fsn3.1229; projection curation/sources/mohammadikouchesfahani-2019-pmc6848837.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC6848837, 111304 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/mohammadikouchesfahani-2019-pmc6848837.json.
  snapshot_sha256: fdd34d18fbaf4bd7ef8cddf3328743a79bf0813e0483bbc3b30a9de42da8eab0
- evidence_id: src-molale-tom-2024-pmc10845987
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10845987/
  locator: PMCID PMC10845987; DOI 10.1128/spectrum.03359-23; projection curation/sources/molale-tom-2024-pmc10845987.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC10845987, 163485 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/molale-tom-2024-pmc10845987.json.
  snapshot_sha256: 53fa5145eddb9097e82e05a2a14aab27601ae2c1e37c98b954b915d8feb02cfc
- evidence_id: src-mulcahy-2008-pmc2581603
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2581603/
  locator: PMCID PMC2581603; DOI 10.1371/journal.ppat.1000213; projection curation/sources/mulcahy-2008-pmc2581603.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC2581603, 154691 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/mulcahy-2008-pmc2581603.json.
  snapshot_sha256: 952aaadc13d5ba7eec4f07dd26d5ef0dd2280f4f2e0cb180841fccac899f5a3a
- evidence_id: src-natale-2026-pmc13830476
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13830476/
  locator: PMCID PMC13830476; DOI 10.1007/s00449-026-03440-5; projection curation/sources/natale-2026-pmc13830476.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13830476, 100708 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/natale-2026-pmc13830476.json.
  snapshot_sha256: a2e50662270664ac9d80ae7f6007981642c1c73327c023b445fb23332561b47b
- evidence_id: src-noe-2026-pmc13055311
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13055311/
  locator: PMCID PMC13055311; DOI 10.1128/spectrum.02492-25; projection curation/sources/noe-2026-pmc13055311.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13055311, 127373 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/noe-2026-pmc13055311.json.
  snapshot_sha256: 6ac55753b2618ef29a730ea382b289e8a6565aba733c34007df92e10a65c91d6
- evidence_id: src-nong-2026-pmc13846085
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13846085/
  locator: PMCID PMC13846085; DOI 10.1186/s13036-026-00769-z; projection curation/sources/nong-2026-pmc13846085.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13846085, 162923 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/nong-2026-pmc13846085.json.
  snapshot_sha256: f9dc5c4849e4d7b4de1963c81c61795a73f0e27380e04819d0b4969d6ce484a4
- evidence_id: src-ohyama-2026-pmc13689481
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13689481/
  locator: PMCID PMC13689481; DOI 10.1128/spectrum.01838-26; projection curation/sources/ohyama-2026-pmc13689481.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13689481, 115194 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/ohyama-2026-pmc13689481.json.
  snapshot_sha256: 15200aaa31eaa6da9c3e3ef495fdf10c17d2d10c48ca643aa66d265582089dc7
- evidence_id: src-okada-2026-pmc12959844
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12959844/
  locator: PMCID PMC12959844; DOI 10.1099/ijsem.0.007016; projection curation/sources/okada-2026-pmc12959844.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12959844, 102277 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/okada-2026-pmc12959844.json.
  snapshot_sha256: 987f10dbe800b4171b4b00bd825e3a9cb336d758867808361b164d5b60a7e38e
- evidence_id: src-orizola-2020-pmc7260758
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7260758/
  locator: PMCID PMC7260758; DOI 10.1186/s12896-020-00625-y; projection curation/sources/orizola-2020-pmc7260758.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC7260758, 106055 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/orizola-2020-pmc7260758.json.
  snapshot_sha256: a7f2b95dbc6ad956af543332f6d622d249945b3431bfa6bb524181c74871cbdb
- evidence_id: src-ozel-2026-pmc13808019
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13808019/
  locator: PMCID PMC13808019; DOI 10.3390/polym18222821; projection curation/sources/ozel-2026-pmc13808019.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13808019, 146541 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/ozel-2026-pmc13808019.json.
  snapshot_sha256: 7fd16d95a7e52fa5cc6092094d6991a13e91a33c25515ba40e01f3778c3bbe95
- evidence_id: src-reuben-2019-pmc6852909
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6852909/
  locator: PMCID PMC6852909; DOI 10.1186/s12866-019-1626-0; projection curation/sources/reuben-2019-pmc6852909.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC6852909, 191100 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/reuben-2019-pmc6852909.json.
  snapshot_sha256: 8ad7a50ca24f3133e3688ae1e2216485280b61d3436f109d443d42ca727a4982
- evidence_id: src-rile-2026-pmc13456599
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13456599/
  locator: PMCID PMC13456599; DOI 10.1002/1873-3468.70414; projection curation/sources/rile-2026-pmc13456599.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13456599, 141480 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/rile-2026-pmc13456599.json.
  snapshot_sha256: a1a46ddc3f8af7e61e1a8655d55d219536bb03e55491b1cdc270623e2c537f28
- evidence_id: src-sackett-2026-pmc13488337
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13488337/
  locator: PMCID PMC13488337; DOI 10.1128/aem.00250-26; projection curation/sources/sackett-2026-pmc13488337.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13488337, 196331 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/sackett-2026-pmc13488337.json.
  snapshot_sha256: 3d8ff723422f8ddefad35b6042b1c6676463dea6411ebf6c04b16f93422b947e
- evidence_id: src-sallam-2026-pmc13565026
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13565026/
  locator: PMCID PMC13565026; DOI 10.3390/foods15173112; projection curation/sources/sallam-2026-pmc13565026.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13565026, 232532 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/sallam-2026-pmc13565026.json.
  snapshot_sha256: 711784339c160d79ff37a59d3bc1321ebd8c41255360868398b712c8aab3a79b
- evidence_id: src-schwartz-2017-pmc5592226
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5592226/
  locator: PMCID PMC5592226; DOI 10.3389/fmicb.2017.01717; projection curation/sources/schwartz-2017-pmc5592226.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC5592226, 177684 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/schwartz-2017-pmc5592226.json.
  snapshot_sha256: 415bf74d7722e9411cfdc11ff9e1b4e247551fac7320dc6073dcd39949ab2d07
- evidence_id: src-shabbir-2026-pmc13727561
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13727561/
  locator: PMCID PMC13727561; DOI 10.3389/fmicb.2026.1957002; projection curation/sources/shabbir-2026-pmc13727561.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13727561, 241961 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/shabbir-2026-pmc13727561.json.
  snapshot_sha256: c1f45b159a2edf87093c835816ed1b5944f0b43be6370a973376c61798ea5a70
- evidence_id: src-skovbjerg-2025-pmc12516879
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12516879/
  locator: PMCID PMC12516879; DOI 10.1186/s12879-025-11871-w; projection curation/sources/skovbjerg-2025-pmc12516879.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12516879, 144273 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/skovbjerg-2025-pmc12516879.json.
  snapshot_sha256: d9b2b8c0211d4df2c3a55ca1c1f946a9dd3d380dc184a05ad3a1c0ffc7a4a02d
- evidence_id: src-tardy-2026-pmc13831260
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13831260/
  locator: PMCID PMC13831260; DOI 10.1016/j.dib.2026.113456; projection curation/sources/tardy-2026-pmc13831260.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13831260, 64201 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/tardy-2026-pmc13831260.json.
  snapshot_sha256: 018f5007b4b9be69ee750dbea13b45c9b6514f9b142a870dbfd9dbbafef8132a
- evidence_id: src-tucci-2025-pmc12418360
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12418360/
  locator: PMCID PMC12418360; DOI 10.1002/gch2.202500367; projection curation/sources/tucci-2025-pmc12418360.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12418360, 116264 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/tucci-2025-pmc12418360.json.
  snapshot_sha256: ab35ecc24d187cb671de0d286e80fb039dfd65494edef7c51c2fd4f62728264b
- evidence_id: src-turk-dermastia-2026-pmc13590890
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13590890/
  locator: PMCID PMC13590890; DOI 10.1093/ismejo/wrag206; projection curation/sources/turk-dermastia-2026-pmc13590890.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13590890, 132554 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/turk-dermastia-2026-pmc13590890.json.
  snapshot_sha256: 86d2cfde7075c3577c14f6e8710be451ef94e6ac4fd8242b4ebd872b29d2ada9
- evidence_id: src-waldron-2026-pmc13689468
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13689468/
  locator: PMCID PMC13689468; DOI 10.1128/aem.01574-26; projection curation/sources/waldron-2026-pmc13689468.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13689468, 155760 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/waldron-2026-pmc13689468.json.
  snapshot_sha256: feb435733e326a3c3d9aae0449af71d945f5df4f7046b1da7a3e0fb58694f708
- evidence_id: src-wang-2026-pmc12955495
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12955495/
  locator: PMCID PMC12955495; DOI 10.1128/spectrum.00521-25; projection curation/sources/wang-2026-pmc12955495.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12955495, 117553 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/wang-2026-pmc12955495.json.
  snapshot_sha256: 350471456c752339df222bb3051de78ab848d07f89544e32b4f4fe2fb8386380
- evidence_id: src-wurtzel-2012-pmc3460626
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3460626/
  locator: PMCID PMC3460626; DOI 10.1371/journal.ppat.1002945; projection curation/sources/wurtzel-2012-pmc3460626.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC3460626, 189797 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/wurtzel-2012-pmc3460626.json.
  snapshot_sha256: a0ad38fb6a02ea43888e22ccf693005ef0d910c29a93680aecac28a6c14bd4d9
- evidence_id: src-xu-2019-pmc6733808
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6733808/
  locator: PMCID PMC6733808; DOI 10.1007/s11356-019-05287-8; projection curation/sources/xu-2019-pmc6733808.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC6733808, 179377 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/xu-2019-pmc6733808.json.
  snapshot_sha256: 5af859e6d9c8da0393024876f3fedeaf3e4bb7a707ea6d6539f47ba0bc08b119
- evidence_id: src-xu-2026-pmc13807048
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13807048/
  locator: PMCID PMC13807048; DOI 10.3390/pathogens15111180; projection curation/sources/xu-2026-pmc13807048.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13807048, 172089 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/xu-2026-pmc13807048.json.
  snapshot_sha256: 025f940ab219bfbeb9bf0afc341547a295ef6329dd084f5accaf592761924058
- evidence_id: src-youssef-2024-pmc11003902
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC11003902/
  locator: PMCID PMC11003902; DOI 10.1007/s12223-024-01128-5; projection curation/sources/youssef-2024-pmc11003902.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC11003902, 92762 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/youssef-2024-pmc11003902.json.
  snapshot_sha256: 844759407e55f6e69c5e949be69ced1e0daf199baf9e45ddddd40d4304a696d5
- evidence_id: src-zeng-2021-pmc7844134
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7844134/
  locator: PMCID PMC7844134; DOI 10.3389/fmicb.2020.606612; projection curation/sources/zeng-2021-pmc7844134.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC7844134, 161541 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/zeng-2021-pmc7844134.json.
  snapshot_sha256: 1d170d2707d373228a66b0456571ef893760cbaf00887ee9285dd0c55dc71733
- evidence_id: src-zerouki-2021-pmc8317367
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC8317367/
  locator: PMCID PMC8317367; DOI 10.1186/s12864-021-07866-x; projection curation/sources/zerouki-2021-pmc8317367.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC8317367, 165160 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/zerouki-2021-pmc8317367.json.
  snapshot_sha256: 920ac6f15addf5f1a0969890d817de66ebc6b51c3ea5ef4bcee3b64a2c7ba48a
- evidence_id: src-zhang-2013-pmc3679023
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3679023/
  locator: PMCID PMC3679023; DOI 10.1371/journal.pone.0066496; projection curation/sources/zhang-2013-pmc3679023.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC3679023, 153235 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/zhang-2013-pmc3679023.json.
  snapshot_sha256: 5acc5a289ab3d7d0c651c922d368ffbc54d00e8290b7eccb129ac309cbc0c8c8
- evidence_id: src-zheng-2026-pmc13770613
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13770613/
  locator: PMCID PMC13770613; DOI 10.1016/j.engmic.2026.100310; projection curation/sources/zheng-2026-pmc13770613.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13770613, 119804 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/zheng-2026-pmc13770613.json.
  snapshot_sha256: f5ac75d380989f399c4e22382dbf3270431e6774ba47508d432eff4cac2553dc
- evidence_id: metpo-METPO-1000127
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/702
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000127
    (GC content, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000429
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1004
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000429
    (GC low, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000430
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1005
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000430
    (GC mid1, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000431
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1006
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000431
    (GC mid2, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000432
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1007
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000432
    (GC high, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000531
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1105
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000531
    (pH phenotype with numerical limits, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000532
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1106
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000532
    (salinity phenotype with numerical limits, entity_type=CLASS, property_type=None,
    role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000533
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1107
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000533
    (temperature phenotype with numerical limits, entity_type=CLASS, property_type=None,
    role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000601
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1111
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000601
    (oxygen preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000613
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1123
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000613
    (temperature preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000629
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1139
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000629
    (halophily preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000631
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1141
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000631
    (trophic type, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000666
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1176
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000666
    (cell shape, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000697
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1207
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000697
    (gram stain, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000698
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1208
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000698
    (gram positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000699
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1209
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000699
    (gram negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000700
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1210
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000700
    (gram variable, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000701
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1211
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000701
    (motility, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000702
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1212
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000702
    (motile, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000703
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1213
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000703
    (non motile, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000801
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1221
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000801
    (Aerobic respiration, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000802
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1222
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000802
    (Anaerobic respiration, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000806
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1226
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000806
    (Disproportionation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000844
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1264
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000844
    (Methanogenesis, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000870
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1290
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000870
    (sporulation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000871
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1291
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000871
    (spore forming, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000872
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1292
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000872
    (non-spore forming, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000881
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1293
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000881
    (cell length, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000882
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1294
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000882
    (cell width, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1003000
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1373
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1003000
    (pH growth preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1003021
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1383
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1003021
    (pigmentation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005001
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1399
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005001
    (nitrification, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005010
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1400
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005010
    (indole test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005011
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1401
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005011
    (indole test positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005012
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1402
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005012
    (indole test negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005013
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1403
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005013
    (methyl red test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005014
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1404
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005014
    (methyl red test positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005015
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1405
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005015
    (methyl red test negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005016
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1406
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005016
    (Voges-Proskauer test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005017
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1407
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005017
    (Voges-Proskauer test positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005018
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1408
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005018
    (Voges-Proskauer test negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005025
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1410
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005025
    (hemolysis, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005026
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1411
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005026
    (hemolytic, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005027
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1412
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005027
    (non-hemolytic, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005038
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1420
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005038
    (denitrification, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005039
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1421
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005039
    (nitrogen fixation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007005
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1423
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007005
    (flagellar arrangement, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007062
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1425
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007062
    (colony morphology, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007070
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1433
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007070
    (pressure tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007072
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1435
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007072
    (radiation tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007073
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1436
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007073
    (osmotic tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007074
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1437
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007074
    (metal tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007076
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1438
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007076
    (capsule presence, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007077
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1439
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007077
    (biofilm formation capability, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007080
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1440
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007080
    (catalase test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007081
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1441
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007081
    (oxidase test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007082
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1442
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007082
    (urease test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007083
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1443
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007083
    (catalase positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007084
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1444
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007084
    (catalase negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007085
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1445
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007085
    (oxidase positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007086
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1446
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007086
    (oxidase negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007087
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1447
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007087
    (urease positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007088
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1448
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007088
    (urease negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007089
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1449
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007089
    (coagulase activity, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007090
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1450
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007090
    (coagulase positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007091
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1451
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007091
    (coagulase negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007092
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1452
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007092
    (xerophilic phenotype, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000002
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1457
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000002
    (assimilates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000003
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1458
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000003
    (builds acid from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000004
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1459
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000004
    (builds base from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000005
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1460
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000005
    (builds gas from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000006
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1461
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000006
    (uses as carbon source, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000007
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1462
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000007
    (degrades, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000008
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1463
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000008
    (uses as electron acceptor, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000009
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1464
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000009
    (uses as electron donor, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000010
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1465
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000010
    (uses as energy source, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000011
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1466
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000011
    (ferments, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000012
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1467
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000012
    (uses for growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000013
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1468
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000013
    (hydrolyzes, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000014
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1469
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000014
    (uses as nitrogen source, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000016
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1471
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000016
    (oxidizes, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000017
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1472
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000017
    (reduces, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000018
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1473
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000018
    (requires for growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000019
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1474
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000019
    (uses for respiration, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000049
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1504
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000049
    (uses for anaerobic growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000064
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1513
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000064
    (tolerates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000065
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1514
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000065
    (does not tolerate, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000200
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1520
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000200
    (disproportionates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000202
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1522
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000202
    (produces, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000210
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1530
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000210
    (accumulates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000302
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1561
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000302
    (shows activity of, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000517
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1579
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000517
    (grows in, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000601
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1581
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000601
    (denitrifies, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: native-gate-2d93b4f
  kind: validation
  reference: just check
  locator: ruff + assaymech validate + assaymech.seed_audit + pytest -q
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: 'Full native gate passed at commit 2d93b4f (exit 0): ruff passed, assaymech
    validate passed 148 records, seed_audit returned records=148, metpo_role_rows=93,
    sources=122, cmm_links=4, and pytest passed 299 tests (3 skipped).'
- evidence_id: vendored-and-template-gates-2d93b4f
  kind: validation
  reference: just check-vendored; just check-template
  locator: scripts/.vendored_canon_ref; workflow/mech-template.json
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: All 22 governed artifacts matched the pinned claw revision (exit 0), and
    template/workflow profile checks returned status=current and Workflow profile
    valid (exit 0).
- evidence_id: site-build-check-2d93b4f
  kind: validation
  reference: just build-site; just check-site
  locator: build/site/
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Static catalogue built cleanly from commit 2d93b4f and passed check-site
    (148 records, 149 pages, valid bound hashes and local links).
- evidence_id: rights-and-history-audit-2d93b4f
  kind: record_content
  reference: LICENSE-DATA; curation/source-catalogue.json; history/records/
  locator: 60 Wave 2 XML sources (59 CC-BY-4.0, 1 CC-BY-2.0); 115 Wave 2 history sidecars
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: All 60 raw Wave 2 XML <permissions> blocks matched recorded SPDX licenses
    (59 CC-BY-4.0, 1 CC-BY-2.0), all 122 catalogue projection_sha256 digests matched
    on-disk projections with zero stale/orphan facts, all 54 remediated records retained
    append-only CREATE+EDIT sidecars (7 untouched records retained CREATE), and all
    87 prior Wave 1 / initial-seed records and review bundles remained byte-exact
    unchanged.
- evidence_id: wave2-remediation-rereview
  kind: record_content
  reference: Independent adversarial review (3 batch reviewers) + independent remediation
    re-reviewer
  locator: 61 Wave 2 assay records; 7 Blocker AST polarity fixes; 42 Major fixes;
    84 Minor fixes
  accessed_at: '2026-12-10T14:26:41Z'
  support: supports
  summary: Independent re-reviewer verified 7/7 Blocker AST METPO:2000064/2000065
    polarity fixes (0 remaining 'METPO sensitive/resistant to' occurrences), 8/8 METPO
    overclaim removals, 24/24 verbatim XML and cross-section locator fixes, 0/122
    projection SHA mismatches, 0/115 history sidecar mismatches, and PASS verdict
    with 0 residual Blocker or Major defects.
assessments:
- assessment_id: role-METPO-1000127
  area: grounding
  topic: GC content (METPO:1000127) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000127
  evidence_ids:
  - metpo-METPO-1000127
  - wave2-remediation-rereview
- assessment_id: role-METPO-1000429
  area: grounding
  topic: GC low (METPO:1000429) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1000429
  evidence_ids:
  - metpo-METPO-1000429
  - wave2-remediation-rereview
- assessment_id: role-METPO-1000430
  area: grounding
  topic: GC mid1 (METPO:1000430) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1000430
  evidence_ids:
  - metpo-METPO-1000430
  - wave2-remediation-rereview
- assessment_id: role-METPO-1000431
  area: grounding
  topic: GC mid2 (METPO:1000431) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1000431
  evidence_ids:
  - metpo-METPO-1000431
  - wave2-remediation-rereview
- assessment_id: role-METPO-1000432
  area: grounding
  topic: GC high (METPO:1000432) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations.
  target_ids:
  - selection:METPO:1000432
  evidence_ids:
  - metpo-METPO-1000432
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
- assessment_id: role-METPO-1000631
  area: grounding
  topic: trophic type (METPO:1000631) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000631
  evidence_ids:
  - metpo-METPO-1000631
  - wave2-remediation-rereview
- assessment_id: role-METPO-1000666
  area: grounding
  topic: cell shape (METPO:1000666) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 3 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000666
  evidence_ids:
  - metpo-METPO-1000666
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
- assessment_id: role-METPO-1000701
  area: grounding
  topic: motility (METPO:1000701) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 4 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000701
  evidence_ids:
  - metpo-METPO-1000701
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
- assessment_id: role-METPO-1000801
  area: grounding
  topic: Aerobic respiration (METPO:1000801) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000801
  evidence_ids:
  - metpo-METPO-1000801
  - wave2-remediation-rereview
- assessment_id: role-METPO-1000802
  area: grounding
  topic: Anaerobic respiration (METPO:1000802) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000802
  evidence_ids:
  - metpo-METPO-1000802
  - wave2-remediation-rereview
- assessment_id: role-METPO-1000806
  area: grounding
  topic: Disproportionation (METPO:1000806) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000806
  evidence_ids:
  - metpo-METPO-1000806
  - wave2-remediation-rereview
- assessment_id: role-METPO-1000844
  area: grounding
  topic: Methanogenesis (METPO:1000844) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000844
  evidence_ids:
  - metpo-METPO-1000844
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
- assessment_id: role-METPO-1003021
  area: grounding
  topic: pigmentation (METPO:1003021) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 3 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1003021
  evidence_ids:
  - metpo-METPO-1003021
  - wave2-remediation-rereview
- assessment_id: role-METPO-1005001
  area: grounding
  topic: nitrification (METPO:1005001) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1005001
  evidence_ids:
  - metpo-METPO-1005001
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
- assessment_id: role-METPO-1005038
  area: grounding
  topic: denitrification (METPO:1005038) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1005038
  evidence_ids:
  - metpo-METPO-1005038
  - wave2-remediation-rereview
- assessment_id: role-METPO-1005039
  area: grounding
  topic: nitrogen fixation (METPO:1005039) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1005039
  evidence_ids:
  - metpo-METPO-1005039
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
- assessment_id: role-METPO-1007062
  area: grounding
  topic: colony morphology (METPO:1007062) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 3 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007062
  evidence_ids:
  - metpo-METPO-1007062
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
- assessment_id: role-METPO-1007077
  area: grounding
  topic: biofilm formation capability (METPO:1007077) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 3 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007077
  evidence_ids:
  - metpo-METPO-1007077
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000002
  area: grounding
  topic: assimilates (METPO:2000002) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000002
  evidence_ids:
  - metpo-METPO-2000002
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000004
  area: grounding
  topic: builds base from (METPO:2000004) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000004
  evidence_ids:
  - metpo-METPO-2000004
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000007
  area: grounding
  topic: degrades (METPO:2000007) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000007
  evidence_ids:
  - metpo-METPO-2000007
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000008
  area: grounding
  topic: uses as electron acceptor (METPO:2000008) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000008
  evidence_ids:
  - metpo-METPO-2000008
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000009
  area: grounding
  topic: uses as electron donor (METPO:2000009) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000009
  evidence_ids:
  - metpo-METPO-2000009
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000010
  area: grounding
  topic: uses as energy source (METPO:2000010) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000010
  evidence_ids:
  - metpo-METPO-2000010
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000012
  area: grounding
  topic: uses for growth (METPO:2000012) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000012
  evidence_ids:
  - metpo-METPO-2000012
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000013
  area: grounding
  topic: hydrolyzes (METPO:2000013) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 21 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000013
  evidence_ids:
  - metpo-METPO-2000013
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000014
  area: grounding
  topic: uses as nitrogen source (METPO:2000014) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000014
  evidence_ids:
  - metpo-METPO-2000014
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000016
  area: grounding
  topic: oxidizes (METPO:2000016) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 6 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000016
  evidence_ids:
  - metpo-METPO-2000016
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000017
  area: grounding
  topic: reduces (METPO:2000017) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 6 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000017
  evidence_ids:
  - metpo-METPO-2000017
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000018
  area: grounding
  topic: requires for growth (METPO:2000018) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000018
  evidence_ids:
  - metpo-METPO-2000018
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000019
  area: grounding
  topic: uses for respiration (METPO:2000019) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000019
  evidence_ids:
  - metpo-METPO-2000019
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000049
  area: grounding
  topic: uses for anaerobic growth (METPO:2000049) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000049
  evidence_ids:
  - metpo-METPO-2000049
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000064
  area: grounding
  topic: tolerates (METPO:2000064) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 14 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000064
  evidence_ids:
  - metpo-METPO-2000064
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000065
  area: grounding
  topic: does not tolerate (METPO:2000065) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 14 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000065
  evidence_ids:
  - metpo-METPO-2000065
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000200
  area: grounding
  topic: disproportionates (METPO:2000200) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000200
  evidence_ids:
  - metpo-METPO-2000200
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000202
  area: grounding
  topic: produces (METPO:2000202) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 21 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000202
  evidence_ids:
  - metpo-METPO-2000202
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000210
  area: grounding
  topic: accumulates (METPO:2000210) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 3 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000210
  evidence_ids:
  - metpo-METPO-2000210
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000302
  area: grounding
  topic: shows activity of (METPO:2000302) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 25 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000302
  evidence_ids:
  - metpo-METPO-2000302
  - wave2-remediation-rereview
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
  - wave2-remediation-rereview
- assessment_id: role-METPO-2000601
  area: grounding
  topic: denitrifies (METPO:2000601) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000601
  evidence_ids:
  - metpo-METPO-2000601
  - wave2-remediation-rereview
- assessment_id: assay-abts-spectrophotometric-laccase-assay
  area: evidence
  topic: ABTS 420 nm spectrophotometric laccase oxidation assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2dot3-polymers-18-02821,
    xml:#sec2dot4-polymers-18-02821, xml:#sec2dot5-polymers-18-02821, xml:#sec2dot6-polymers-18-02821,
    xml:#sec2dot8-polymers-18-02821, xml:#sec3dot5-polymers-18-02821, xml:#sec3dot6-polymers-18-02821,
    xml:#sec3dot7-polymers-18-02821) and pinned METPO (METPO:2000016 (TESTS_PREDICATE),
    METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''U mL-1''), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:abts-spectrophotometric-laccase-assay
  evidence_ids:
  - src-ozel-2026-pmc13808019
  - metpo-METPO-2000016
  - metpo-METPO-2000302
  - wave2-remediation-rereview
- assessment_id: assay-acc-deaminase-dnph-colorimetric-assay
  area: evidence
  topic: Dworkin-Foster ACC sole-nitrogen DNPH 540 nm ACC deaminase colorimetric assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec011, xml:#sec012,
    xml:#sec023, xml:#sec028) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000007
    (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative
    or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap,
    source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:acc-deaminase-dnph-colorimetric-assay
  evidence_ids:
  - src-halo-2026-pmc13754142
  - metpo-METPO-2000302
  - metpo-METPO-2000007
  - wave2-remediation-rereview
- assessment_id: assay-acetylene-block-n2o-denitrification-assay
  area: evidence
  topic: Acetylene-inhibition (C2H2 block) headspace GC N2O potential denitrification
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec0004, xml:#sec0006,
    xml:#sec0007, xml:#sec0008, xml:#sec0010) and pinned METPO (METPO:1005038 (MEASURES_PHENOTYPE),
    METPO:1000802 (MEASURES_PHENOTYPE), METPO:2000601 (TESTS_PREDICATE), METPO:2000008
    (TESTS_PREDICATE)): operational method, measurement readout (unit ''ng g-1 wet
    sediment h-1''), explicit controls research gap, explicit cmmmech gap, source
    license, and study limitations match primary source bytes post-remediation with
    zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:acetylene-block-n2o-denitrification-assay
  evidence_ids:
  - src-tardy-2026-pmc13831260
  - metpo-METPO-1005038
  - metpo-METPO-1000802
  - metpo-METPO-2000601
  - metpo-METPO-2000008
  - wave2-remediation-rereview
- assessment_id: assay-adler-capillary-chemotaxis-assay
  area: evidence
  topic: Modified Adler 1-uL capillary bacterial chemotaxis CFU assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s1.2, xml:#s3.1, xml:#s3.4,
    xml:#s3.5, xml:#sm1) and pinned METPO (METPO:1000701 (MEASURES_PHENOTYPE)): operational
    method, measurement readout (unit ''CFU''), 2 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:adler-capillary-chemotaxis-assay
  evidence_ids:
  - src-allard-massicotte-2016-pmc5137498
  - metpo-METPO-1000701
  - wave2-remediation-rereview
- assessment_id: assay-aerobic-methanotrophy-headspace-gc-assay
  area: evidence
  topic: Nitrate mineral salts (NMS) serum-bottle headspace GC-FID methane-oxidation
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-3, xml:#s3-1)
    and pinned METPO (METPO:2000016 (TESTS_PREDICATE)): operational method, measurement
    readout (unit ''nmol·L-1''), explicit controls research gap, explicit cmmmech
    gap, source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:aerobic-methanotrophy-headspace-gc-assay
  evidence_ids:
  - src-butarelli-2026-pmc12911358
  - metpo-METPO-2000016
  - wave2-remediation-rereview
- assessment_id: assay-ahl-chromobacterium-cv026-biosensor-assay
  area: evidence
  topic: Chromobacterium violaceum CV026 parallel-streak AHL quorum-sensing biosensor
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2dot1-pathogens-15-01180,
    xml:#sec2dot5-pathogens-15-01180, xml:#sec3dot4-pathogens-15-01180) and pinned
    METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout
    (unit omitted (qualitative or unresolved source unit)), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:ahl-chromobacterium-cv026-biosensor-assay
  evidence_ids:
  - src-xu-2026-pmc13807048
  - metpo-METPO-2000202
  - wave2-remediation-rereview
- assessment_id: assay-arginine-dihydrolase-mineral-oil-assay
  area: evidence
  topic: Mineral-oil-overlaid arginine dihydrolase tube assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec12, xml:#Sec4, xml:#Sec5)
    and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000004 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:arginine-dihydrolase-mineral-oil-assay
  evidence_ids:
  - src-xu-2019-pmc6733808
  - metpo-METPO-2000302
  - metpo-METPO-2000004
  - wave2-remediation-rereview
- assessment_id: assay-autoaggregation-spectrophotometric-assay
  area: evidence
  topic: Spectrophotometric 2-hour PBS suspension microbial auto-aggregation assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec16, xml:#Sec25, xml:#Sec41,
    xml:#Sec42, xml:#Sec49) and pinned METPO (explicit metpo research gap): operational
    method, measurement readout (unit ''%''), 1 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:autoaggregation-spectrophotometric-assay
  evidence_ids:
  - src-reuben-2019-pmc6852909
  - wave2-remediation-rereview
- assessment_id: assay-auxotrophy-minimal-medium-rescue-assay
  area: evidence
  topic: 96-well M9 minimal-medium nutrient-omission and growth-factor rescue auxotrophy
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-2, xml:#s2-5,
    xml:#s3-1, xml:#s3-3, xml:#s4) and pinned METPO (METPO:2000018 (TESTS_PREDICATE),
    METPO:2000002 (TESTS_PREDICATE)): operational method, measurement readout (unit
    omitted (qualitative or unresolved source unit)), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:auxotrophy-minimal-medium-rescue-assay
  evidence_ids:
  - src-noe-2026-pmc13055311
  - metpo-METPO-2000018
  - metpo-METPO-2000002
  - wave2-remediation-rereview
- assessment_id: assay-bacteriochlorophyll-carotenoid-hplc-pigment-assay
  area: evidence
  topic: Acetone-methanol extraction reversed-phase HPLC-DAD bacteriochlorophyll and
    carotenoid assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2.1, xml:#sec2.2,
    xml:#sec2.3, xml:#sec4.1, xml:#sec4.2, xml:#sec4.3) and pinned METPO (METPO:1003021
    (MEASURES_PHENOTYPE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement
    readout (unit ''molecules per cell''), 2 sourced control block(s), explicit cmmmech
    gap, source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - src-chen-2023-pmc10443036
  - metpo-METPO-1003021
  - metpo-METPO-2000202
  - wave2-remediation-rereview
- assessment_id: assay-bacteriocin-cfs-agar-well-diffusion-assay
  area: evidence
  topic: pH-neutralized, heat- and catalase-treated CFS agar well-diffusion bacteriocin
    screening assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec18, xml:#Sec21, xml:#Sec27,
    xml:#Sec45, xml:#Sec5) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational
    method, measurement readout (unit ''mm''), 1 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:bacteriocin-cfs-agar-well-diffusion-assay
  evidence_ids:
  - src-reuben-2019-pmc6852909
  - metpo-METPO-2000202
  - wave2-remediation-rereview
- assessment_id: assay-batch-ammonia-oxidation-nitrification-assay
  area: evidence
  topic: Batch freshwater-medium Griess/indophenol ammonia-oxidation (nitrification)
    kinetic assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2-1, xml:#sec2-3,
    xml:#sec2-4, xml:#sec2-5, xml:#sec2-8, xml:#sec3-1, xml:#sec3-2, xml:#sec4) and
    pinned METPO (METPO:1005001 (MEASURES_PHENOTYPE), METPO:1000631 (MEASURES_PHENOTYPE),
    METPO:2000016 (TESTS_PREDICATE), METPO:2000009 (TESTS_PREDICATE), METPO:2000010
    (TESTS_PREDICATE)): operational method, measurement readout (unit ''fmol NO2-
    cell-1 h-1''), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  evidence_ids:
  - src-lehtovirta-morley-2016-pmc4830249
  - metpo-METPO-1005001
  - metpo-METPO-1000631
  - metpo-METPO-2000016
  - metpo-METPO-2000009
  - metpo-METPO-2000010
  - wave2-remediation-rereview
- assessment_id: assay-bile-esculin-azide-agar-assay
  area: evidence
  topic: Bile Esculin Azide (BEA) selective-differential agar assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2dot2-foods-15-03112,
    xml:#sec2dot5-foods-15-03112, xml:#sec3dot1-foods-15-03112, xml:#sec3dot7-foods-15-03112)
    and pinned METPO (METPO:2000013 (TESTS_PREDICATE)): operational method, measurement
    readout (unit ''log10 CFU/g''), 1 sourced control block(s), explicit cmmmech gap,
    source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:bile-esculin-azide-agar-assay
  evidence_ids:
  - src-sallam-2026-pmc13565026
  - metpo-METPO-2000013
  - wave2-remediation-rereview
- assessment_id: assay-birchwood-xylan-congo-red-xylanase-assay
  area: evidence
  topic: Birchwood xylan Congo-red agar xylanase clearance plate assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec19, xml:#Sec4) and
    pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000007 (TESTS_PREDICATE),
    METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''mm''), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:birchwood-xylan-congo-red-xylanase-assay
  evidence_ids:
  - src-zerouki-2021-pmc8317367
  - metpo-METPO-2000013
  - metpo-METPO-2000007
  - metpo-METPO-2000302
  - wave2-remediation-rereview
- assessment_id: assay-candida-serum-germ-tube-assay
  area: evidence
  topic: Fetal bovine serum Candida germ tube microscopy assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2-2, xml:#sec4-1,
    xml:#sec4-4) and pinned METPO (METPO:1000666 (MEASURES_PHENOTYPE)): operational
    method, measurement readout (unit ''%''), 1 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:candida-serum-germ-tube-assay
  evidence_ids:
  - src-larkin-2017-pmc5404565
  - metpo-METPO-1000666
  - wave2-remediation-rereview
- assessment_id: assay-chemolithotrophic-sulfur-oxidation-ic-assay
  area: evidence
  topic: Ion-chromatography sulfate production and acidification chemolithotrophic
    sulfur-oxidation assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-2, xml:#s2-7,
    xml:#s3-1, xml:#s3-3) and pinned METPO (METPO:2000016 (TESTS_PREDICATE), METPO:2000009
    (TESTS_PREDICATE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement
    readout (unit ''mM''), 1 sourced control block(s), explicit cmmmech gap, source
    license, and study limitations match primary source bytes post-remediation with
    zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay
  evidence_ids:
  - src-sackett-2026-pmc13488337
  - metpo-METPO-2000016
  - metpo-METPO-2000009
  - metpo-METPO-2000202
  - wave2-remediation-rereview
- assessment_id: assay-clark-electrode-oxygen-respiration-assay
  area: evidence
  topic: Hansatech Clark-type polarographic oxygraph microbial oxygen-respiration
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#feb270414-sec-0011, xml:#feb270414-sec-0012,
    xml:#feb270414-sec-0019) and pinned METPO (METPO:1000801 (MEASURES_PHENOTYPE),
    METPO:2000019 (TESTS_PREDICATE), METPO:2000009 (TESTS_PREDICATE)): operational
    method, measurement readout (unit ''nmol O2 min-1 mg-1''), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:clark-electrode-oxygen-respiration-assay
  evidence_ids:
  - src-rile-2026-pmc13456599
  - metpo-METPO-1000801
  - metpo-METPO-2000019
  - metpo-METPO-2000009
  - wave2-remediation-rereview
- assessment_id: assay-colloidal-chitin-lugols-chitinase-assay
  area: evidence
  topic: Colloidal chitin agar Lugol's iodine chitinase hydrolysis plate assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec19, xml:#sec24, xml:#sec38)
    and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000007 (TESTS_PREDICATE),
    METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit
    omitted (qualitative or unresolved source unit)), explicit controls research gap,
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:colloidal-chitin-lugols-chitinase-assay
  evidence_ids:
  - src-shabbir-2026-pmc13727561
  - metpo-METPO-2000013
  - metpo-METPO-2000007
  - metpo-METPO-2000302
  - wave2-remediation-rereview
- assessment_id: assay-congo-red-rdar-colony-biofilm-assay
  area: evidence
  topic: Salt-free Congo red and Coomassie blue rdar colony biofilm morphotype assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec11, xml:#Sec3, xml:#Sec5,
    xml:#Sec7) and pinned METPO (METPO:1007077 (MEASURES_PHENOTYPE), METPO:1007062
    (MEASURES_PHENOTYPE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:congo-red-rdar-colony-biofilm-assay
  evidence_ids:
  - src-dieltjens-2020-pmc6952394
  - metpo-METPO-1007077
  - metpo-METPO-1007062
  - metpo-METPO-2000202
  - wave2-remediation-rereview
- assessment_id: assay-dapi-epifluorescence-total-cell-count-assay
  area: evidence
  topic: Formaldehyde-fixed 0.2 um polycarbonate filter DAPI epifluorescence microbial
    count assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec18, xml:#sec3, xml:#sec4)
    and pinned METPO (explicit metpo research gap): operational method, measurement
    readout (unit ''bacteria per cell''), 1 sourced control block(s), explicit cmmmech
    gap, source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:dapi-epifluorescence-total-cell-count-assay
  evidence_ids:
  - src-turk-dermastia-2026-pmc13590890
  - wave2-remediation-rereview
- assessment_id: assay-dna-gc-content-hplc-nucleoside-assay
  area: evidence
  topic: Nuclease P1 digestion reversed-phase HPLC-UV (270 nm) genomic DNA G+C content
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-2, xml:#s3-1, xml:#s3-3)
    and pinned METPO (METPO:1000127 (MEASURES_PHENOTYPE)): operational method, measurement
    readout (unit ''mol%''), explicit controls research gap, explicit cmmmech gap,
    source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:dna-gc-content-hplc-nucleoside-assay
  evidence_ids:
  - src-okada-2026-pmc12959844
  - metpo-METPO-1000127
  - wave2-remediation-rereview
- assessment_id: assay-egg-yolk-mcclung-toabe-lecithinase-assay
  area: evidence
  topic: McClung-Toabe egg yolk agar lecithinase plate assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-3, xml:#s3-2)
    and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay
  evidence_ids:
  - src-molale-tom-2024-pmc10845987
  - metpo-METPO-2000013
  - metpo-METPO-2000302
  - wave2-remediation-rereview
- assessment_id: assay-endospore-germination-od600-kinetics-assay
  area: evidence
  topic: 96-well microplate heat-activated endospore L-alanine germination OD600 reduction
    kinetics assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-3, xml:#s2-4,
    xml:#s4-1, xml:#s4-2, xml:#s4-3) and pinned METPO (explicit metpo research gap):
    operational method, measurement readout (unit ''%''), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:endospore-germination-od600-kinetics-assay
  evidence_ids:
  - src-gao-2026-pmc13556211
  - wave2-remediation-rereview
- assessment_id: assay-eps-phenol-sulfuric-microplate-assay
  area: evidence
  topic: Ethanol-precipitated exopolysaccharide (EPS) phenol-sulfuric acid 490 nm
    microplate assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-3, xml:#s4-1, xml:#s4-6,
    xml:#s4-8) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method,
    measurement readout (unit omitted (qualitative or unresolved source unit)), 1
    sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:eps-phenol-sulfuric-microplate-assay
  evidence_ids:
  - src-deng-2025-pmc12502750
  - metpo-METPO-2000202
  - wave2-remediation-rereview
- assessment_id: assay-esbl-combination-disk-confirmation-assay
  area: evidence
  topic: CLSI cephalosporin-clavulanate combination disk ESBL confirmation assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec008, xml:#sec019,
    xml:#sec021, xml:#sec022) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000064
    (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement
    readout (unit ''mm''), 2 sourced control block(s), explicit cmmmech gap, source
    license, and study limitations match primary source bytes post-remediation with
    zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:esbl-combination-disk-confirmation-assay
  evidence_ids:
  - src-lin-2026-pmc13196923
  - metpo-METPO-2000302
  - metpo-METPO-2000064
  - metpo-METPO-2000065
  - wave2-remediation-rereview
- assessment_id: assay-etest-gradient-strip-mic-assay
  area: evidence
  topic: ETEST antimicrobial gradient-diffusion strip MIC assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#dkae271-s2.1, xml:#dkae271-s2.2,
    xml:#dkae271-s2.3, xml:#dkae271-s3.2.1, xml:#dkae271-s3.2.2, xml:#dkae271-s3.3.1,
    xml:#dkae271-s3.3.2, xml:#dkae271-s4) and pinned METPO (METPO:2000064 (TESTS_PREDICATE),
    METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''mg/L''), 1 sourced control block(s), explicit cmmmech gap, source license, and
    study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:etest-gradient-strip-mic-assay
  evidence_ids:
  - src-massip-2024-pmc11441990
  - metpo-METPO-2000064
  - metpo-METPO-2000065
  - wave2-remediation-rereview
- assessment_id: assay-fame-midi-gc-chemotaxonomy-assay
  area: evidence
  topic: MIDI Sherlock cellular fatty acid methyl ester (FAME) GC chemotaxonomy assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2b, xml:#s3d, xml:#s4a,
    xml:#s4d) and pinned METPO (explicit metpo research gap): operational method,
    measurement readout (unit ''%''), explicit controls research gap, explicit cmmmech
    gap, source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:fame-midi-gc-chemotaxonomy-assay
  evidence_ids:
  - src-emerson-2007-pmc1930151
  - wave2-remediation-rereview
- assessment_id: assay-filter-mating-conjugation-frequency-assay
  area: evidence
  topic: 0.22-um membrane filter-mating bacterial plasmid conjugation frequency assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-4, xml:#s3-4)
    and pinned METPO (explicit metpo research gap): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), explicit controls
    research gap, explicit cmmmech gap, source license, and study limitations match
    primary source bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:filter-mating-conjugation-frequency-assay
  evidence_ids:
  - src-wang-2026-pmc12955495
  - wave2-remediation-rereview
- assessment_id: assay-flow-cytometry-pi-viability-assay
  area: evidence
  topic: Propidium iodide (35 uM) single-dye flow cytometry microbial membrane-integrity
    viability assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-4, xml:#s4-1,
    xml:#s4-4, xml:#s4-6) and pinned METPO (explicit metpo research gap): operational
    method, measurement readout (unit ''%''), 3 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:flow-cytometry-pi-viability-assay
  evidence_ids:
  - src-waldron-2026-pmc13689468
  - wave2-remediation-rereview
- assessment_id: assay-ftir-biotyper-whole-cell-typing-assay
  area: evidence
  topic: Bruker IR Biotyper transmission FTIR whole-cell bacterial strain-typing assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-2, xml:#s2-3,
    xml:#s3-1, xml:#s3-2, xml:#s3-3-3, xml:#s3-3-5) and pinned METPO (explicit metpo
    research gap): operational method, measurement readout (unit omitted (qualitative
    or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap,
    source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:ftir-biotyper-whole-cell-typing-assay
  evidence_ids:
  - src-aja-macaya-2026-pmc13556242
  - wave2-remediation-rereview
- assessment_id: assay-gravimetric-dry-cell-weight-od600-assay
  area: evidence
  topic: Oven-dried gravimetric dry cell weight (DCW) and OD600 biomass calibration
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec0008, xml:#sec0010,
    xml:#sec0014, xml:#sec0020) and pinned METPO (explicit metpo research gap): operational
    method, measurement readout (unit ''g DCW/L per OD600 unit''), explicit controls
    research gap, explicit cmmmech gap, source license, and study limitations match
    primary source bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:gravimetric-dry-cell-weight-od600-assay
  evidence_ids:
  - src-zheng-2026-pmc13770613
  - wave2-remediation-rereview
- assessment_id: assay-hungate-roll-tube-anaerobic-isolation-assay
  area: evidence
  topic: Hungate roll-tube strict-anaerobic colony isolation assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec002, xml:#sec003)
    and pinned METPO (METPO:2000049 (TESTS_PREDICATE)): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:hungate-roll-tube-anaerobic-isolation-assay
  evidence_ids:
  - src-huynh-2015-pmc4382158
  - metpo-METPO-2000049
  - wave2-remediation-rereview
- assessment_id: assay-hydrocarbon-degradation-2-6-dcpip-assay
  area: evidence
  topic: Bushnell-Haas 2,6-DCPIP 609 nm redox-indicator hydrocarbon-degradation screening
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#S2.SS1.SSS1, xml:#S2.SS2.SSS1,
    xml:#S3.SS2, xml:#S4) and pinned METPO (METPO:2000007 (TESTS_PREDICATE), METPO:2000016
    (TESTS_PREDICATE)): operational method, measurement readout (unit ''%''), 1 sourced
    control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:hydrocarbon-degradation-2-6-dcpip-assay
  evidence_ids:
  - src-garcia-2026-pmc13040789
  - metpo-METPO-2000007
  - metpo-METPO-2000016
  - wave2-remediation-rereview
- assessment_id: assay-hydrogenotrophic-methanogenesis-gc-assay
  area: evidence
  topic: Headspace GC-TCD hydrogenotrophic methanogenesis (CH4 production rate) serum-bottle
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#gch270035-sec-0030, xml:#gch270035-sec-0040,
    xml:#gch270035-sec-0050, xml:#gch270035-sec-0130, xml:#gch270035-sec-0140, xml:#gch270035-sec-0150)
    and pinned METPO (METPO:1000844 (MEASURES_PHENOTYPE), METPO:2000202 (TESTS_PREDICATE),
    METPO:2000009 (TESTS_PREDICATE), METPO:2000010 (TESTS_PREDICATE)): operational
    method, measurement readout (unit ''me-eq/d''), 1 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:hydrogenotrophic-methanogenesis-gc-assay
  evidence_ids:
  - src-tucci-2025-pmc12418360
  - metpo-METPO-1000844
  - metpo-METPO-2000202
  - metpo-METPO-2000009
  - metpo-METPO-2000010
  - wave2-remediation-rereview
- assessment_id: assay-hypermucoviscosity-string-test-assay
  area: evidence
  topic: Colony loop-stretch hypermucoviscosity string test assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-4, xml:#s3-1,
    xml:#s3-3) and pinned METPO (METPO:1007062 (MEASURES_PHENOTYPE)): operational
    method, measurement readout (unit omitted (qualitative or unresolved source unit)),
    explicit controls research gap, explicit cmmmech gap, source license, and study
    limitations match primary source bytes post-remediation with zero unresolved Blocker
    or Major findings.'
  target_ids:
  - AssayMech:hypermucoviscosity-string-test-assay
  evidence_ids:
  - src-ohyama-2026-pmc13689481
  - metpo-METPO-1007062
  - wave2-remediation-rereview
- assessment_id: assay-inorganic-sulfur-disproportionation-assay
  area: evidence
  topic: Anaerobic ferrihydrite-scavenged ion-chromatography and ferrozine inorganic
    sulfur disproportionation assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2dot1-microorganisms-14-01916,
    xml:#sec2dot2-microorganisms-14-01916, xml:#sec3dot2-microorganisms-14-01916)
    and pinned METPO (METPO:1000806 (MEASURES_PHENOTYPE), METPO:2000200 (TESTS_PREDICATE),
    METPO:2000049 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''mM''), 1 sourced control block(s), explicit cmmmech gap, source license, and
    study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:inorganic-sulfur-disproportionation-assay
  evidence_ids:
  - src-cui-2026-pmc13609358
  - metpo-METPO-1000806
  - metpo-METPO-2000200
  - metpo-METPO-2000049
  - wave2-remediation-rereview
- assessment_id: assay-isothermal-microcalorimetry-tam-growth-assay
  area: evidence
  topic: TAM III 48-channel isothermal batch microcalorimetry microbial growth and
    susceptibility assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2dot3-jof-05-00103,
    xml:#sec2dot4-jof-05-00103, xml:#sec2dot5-jof-05-00103, xml:#sec3dot1-jof-05-00103,
    xml:#sec3dot3-jof-05-00103, xml:#sec3dot4-jof-05-00103) and pinned METPO (METPO:2000064
    (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement
    readout (unit ''uW''), 2 sourced control block(s), explicit cmmmech gap, source
    license, and study limitations match primary source bytes post-remediation with
    zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:isothermal-microcalorimetry-tam-growth-assay
  evidence_ids:
  - src-di-luca-2019-pmc6958376
  - metpo-METPO-2000064
  - metpo-METPO-2000065
  - wave2-remediation-rereview
- assessment_id: assay-l-asparaginase-phenol-red-plate-assay
  area: evidence
  topic: Phenol-red Czapek-Dox L-asparaginase agar plate screening assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec10, xml:#Sec13, xml:#Sec20)
    and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000004 (TESTS_PREDICATE),
    METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit
    omitted (qualitative or unresolved source unit)), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:l-asparaginase-phenol-red-plate-assay
  evidence_ids:
  - src-chung-2021-pmc8600724
  - metpo-METPO-2000013
  - metpo-METPO-2000004
  - metpo-METPO-2000302
  - wave2-remediation-rereview
- assessment_id: assay-maldi-tof-blood-culture-identification-assay
  area: evidence
  topic: Direct-from-blood-culture MALDI-TOF MS microbial protein-fingerprint identification
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2a, xml:#s2b1, xml:#s2b2,
    xml:#s2c, xml:#s2d, xml:#s3a, xml:#s3b, xml:#s3c, xml:#s4) and pinned METPO (explicit
    metpo research gap): operational method, measurement readout (unit omitted (qualitative
    or unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap,
    source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:maldi-tof-blood-culture-identification-assay
  evidence_ids:
  - src-la-scola-2009-pmc2777307
  - wave2-remediation-rereview
- assessment_id: assay-mbec-calgary-peg-biofilm-assay
  area: evidence
  topic: Calgary Biofilm Device (96-peg lid) Minimum Biofilm Eradication Concentration
    (MBEC) assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2e, xml:#s2g, xml:#s4a,
    xml:#s4c, xml:#s4f, xml:#s4g) and pinned METPO (METPO:1007077 (MEASURES_PHENOTYPE),
    METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational
    method, measurement readout (unit omitted (qualitative or unresolved source unit)),
    1 sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:mbec-calgary-peg-biofilm-assay
  evidence_ids:
  - src-mulcahy-2008-pmc2581603
  - metpo-METPO-1007077
  - metpo-METPO-2000064
  - metpo-METPO-2000065
  - wave2-remediation-rereview
- assessment_id: assay-mcim-ecim-carbapenemase-inactivation-assay
  area: evidence
  topic: Modified and EDTA-modified carbapenem inactivation method (mCIM/eCIM) assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec10, xml:#Sec11, xml:#Sec3,
    xml:#Sec7) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000013 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:mcim-ecim-carbapenemase-inactivation-assay
  evidence_ids:
  - src-martins-2026-pmc13824110
  - metpo-METPO-2000302
  - metpo-METPO-2000013
  - wave2-remediation-rereview
- assessment_id: assay-natural-competence-transformation-frequency-assay
  area: evidence
  topic: Inducible-competence genomic-DNA natural transformation frequency CFU assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2c, xml:#s2d, xml:#s2e,
    xml:#s3a, xml:#s3b, xml:#s3h) and pinned METPO (explicit metpo research gap):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:natural-competence-transformation-frequency-assay
  evidence_ids:
  - src-lo-scrudato-2012-pmc3380833
  - wave2-remediation-rereview
- assessment_id: assay-nitrocefin-ampc-betalactamase-kinetic-assay
  area: evidence
  topic: Cell-free nitrocefin 490 nm recombinant AmpC beta-lactamase inhibition kinetic
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2.4, xml:#sec2.7,
    xml:#sec2.8, xml:#sec4.13, xml:#sec4.14) and pinned METPO (explicit metpo research
    gap): operational method, measurement readout (unit ''uM''), 2 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay
  evidence_ids:
  - src-mailhot-2026-pmc13523501
  - wave2-remediation-rereview
- assessment_id: assay-novobiocin-disk-susceptibility-assay
  area: evidence
  topic: 5 ug novobiocin disk diffusion susceptibility assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2a, xml:#s2b, xml:#s3a)
    and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)):
    operational method, measurement readout (unit ''mm''), explicit controls research
    gap, explicit cmmmech gap, source license, and study limitations match primary
    source bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:novobiocin-disk-susceptibility-assay
  evidence_ids:
  - src-zhang-2013-pmc3679023
  - metpo-METPO-2000064
  - metpo-METPO-2000065
  - wave2-remediation-rereview
- assessment_id: assay-o129-vibriostatic-disk-susceptibility-assay
  area: evidence
  topic: Vibriostatic agent O/129 (10 ug and 150 ug) susceptibility assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2, xml:#s3) and pinned
    METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational
    method, measurement readout (unit omitted (qualitative or unresolved source unit)),
    2 sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:o129-vibriostatic-disk-susceptibility-assay
  evidence_ids:
  - src-schwartz-2017-pmc5592226
  - metpo-METPO-2000064
  - metpo-METPO-2000065
  - wave2-remediation-rereview
- assessment_id: assay-optochin-disk-susceptibility-assay
  area: evidence
  topic: Optochin disk susceptibility blood-agar identification assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec16, xml:#Sec17, xml:#Sec5,
    xml:#Sec6) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)):
    operational method, measurement readout (unit ''mm''), explicit controls research
    gap, explicit cmmmech gap, source license, and study limitations match primary
    source bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:optochin-disk-susceptibility-assay
  evidence_ids:
  - src-skovbjerg-2025-pmc12516879
  - metpo-METPO-2000064
  - metpo-METPO-2000065
  - wave2-remediation-rereview
- assessment_id: assay-phage-adsorption-rate-kinetics-assay
  area: evidence
  topic: Chloramphenicol-arrested bacteriophage adsorption rate constant (k) and endpoint
    kinetics assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-10, xml:#s2-11, xml:#s2-12,
    xml:#s3-3, xml:#s3-4, xml:#s4) and pinned METPO (explicit metpo research gap):
    operational method, measurement readout (unit ''mL/min''), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:phage-adsorption-rate-kinetics-assay
  evidence_ids:
  - src-asare-2026-pmc13780331
  - wave2-remediation-rereview
- assessment_id: assay-phage-one-step-growth-burst-size-assay
  area: evidence
  topic: Bacteriophage one-step growth curve latent-period and burst-size plaque assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2b1, xml:#s2b2, xml:#s3)
    and pinned METPO (explicit metpo research gap): operational method, measurement
    readout (unit ''phages per cell''), explicit controls research gap, explicit cmmmech
    gap, source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:phage-one-step-growth-burst-size-assay
  evidence_ids:
  - src-chhibber-2013-pmc3572146
  - wave2-remediation-rereview
- assessment_id: assay-phb-crotonic-acid-uv-235nm-assay
  area: evidence
  topic: Sodium-hypochlorite extraction crotonic acid 235 nm UV polyhydroxybutyrate
    (PHB) assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec10, xml:#Sec13, xml:#Sec16,
    xml:#Sec5) and pinned METPO (METPO:2000210 (TESTS_PREDICATE), METPO:2000202 (TESTS_PREDICATE)):
    operational method, measurement readout (unit ''mg/ml''), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:phb-crotonic-acid-uv-235nm-assay
  evidence_ids:
  - src-agrawal-2014-pmc4327755
  - metpo-METPO-2000210
  - metpo-METPO-2000202
  - wave2-remediation-rereview
- assessment_id: assay-pnpp-acid-phosphatase-colorimetric-assay
  area: evidence
  topic: p-Nitrophenyl phosphate (pNPP) 405 nm acid phosphatase colorimetric assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2.4, xml:#sec2.6,
    xml:#sec2.7.2, xml:#sec2.7.3, xml:#sec2.8, xml:#sec3.2, xml:#sec3.3, xml:#sec3.3.3)
    and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)):
    operational method, measurement readout (unit ''U/mL''), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:pnpp-acid-phosphatase-colorimetric-assay
  evidence_ids:
  - src-de-almeida-afonso-2025-pmc12290674
  - metpo-METPO-2000013
  - metpo-METPO-2000302
  - wave2-remediation-rereview
- assessment_id: assay-pseudomonas-pyocyanin-chloroform-extraction-assay
  area: evidence
  topic: Chloroform and 0.2 N HCl pyocyanin 520 nm spectrophotometric extraction assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2c, xml:#s3a, xml:#s3q)
    and pinned METPO (METPO:1003021 (MEASURES_PHENOTYPE), METPO:2000202 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay
  evidence_ids:
  - src-wurtzel-2012-pmc3460626
  - metpo-METPO-1003021
  - metpo-METPO-2000202
  - wave2-remediation-rereview
- assessment_id: assay-respiratory-quinone-hplc-chemotaxonomy-assay
  area: evidence
  topic: Reversed-phase HPLC-DAD (275 nm) respiratory quinone chemotaxonomy assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#S4.SS2, xml:#S6, xml:#S7.SS3)
    and pinned METPO (explicit metpo research gap): operational method, measurement
    readout (unit omitted (qualitative or unresolved source unit)), 1 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay
  evidence_ids:
  - src-zeng-2021-pmc7844134
  - wave2-remediation-rereview
- assessment_id: assay-simulated-gastric-intestinal-acid-bile-survival-assay
  area: evidence
  topic: Simulated gastric fluid (pH 2.5 pepsin) and intestinal fluid (3% ox-gall
    pancreatin) CFU survival assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#FPar1, xml:#Sec9) and
    pinned METPO (explicit metpo research gap): operational method, measurement readout
    (unit ''log10 CFU/mL''), 1 sourced control block(s), explicit cmmmech gap, source
    license, and study limitations match primary source bytes post-remediation with
    zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay
  evidence_ids:
  - src-youssef-2024-pmc11003902
  - wave2-remediation-rereview
- assessment_id: assay-sodium-phytate-cobalt-chloride-phytase-assay
  area: evidence
  topic: Modified Chalmers sodium-phytate cobalt-chloride counterstain phytase plate
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#fsn31229-sec-0003, xml:#fsn31229-sec-0011,
    xml:#fsn31229-sec-0012, xml:#fsn31229-sec-0019, xml:#fsn31229-sec-0020) and pinned
    METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational
    method, measurement readout (unit ''mm''), explicit controls research gap, explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:sodium-phytate-cobalt-chloride-phytase-assay
  evidence_ids:
  - src-mohammadikouchesfahani-2019-pmc6848837
  - metpo-METPO-2000013
  - metpo-METPO-2000302
  - wave2-remediation-rereview
- assessment_id: assay-sole-nitrogen-source-minimal-growth-assay
  area: evidence
  topic: Defined minimal-medium OD600 sole-nitrogen-source utilization growth-rate
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec14, xml:#Sec15, xml:#Sec3,
    xml:#Sec4) and pinned METPO (METPO:2000014 (TESTS_PREDICATE), METPO:2000002 (TESTS_PREDICATE),
    METPO:2000012 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''h-1''), 1 sourced control block(s), explicit cmmmech gap, source license, and
    study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:sole-nitrogen-source-minimal-growth-assay
  evidence_ids:
  - src-nong-2026-pmc13846085
  - metpo-METPO-2000014
  - metpo-METPO-2000002
  - metpo-METPO-2000012
  - wave2-remediation-rereview
- assessment_id: assay-subsurface-agar-stab-twitching-motility-assay
  area: evidence
  topic: Subsurface 1% LB agar-plastic stab crystal-violet twitching motility assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-3, xml:#s2-4,
    xml:#s2-5, xml:#s3, xml:#s4-1, xml:#s4-5) and pinned METPO (METPO:1000701 (MEASURES_PHENOTYPE)):
    operational method, measurement readout (unit ''%''), 2 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:subsurface-agar-stab-twitching-motility-assay
  evidence_ids:
  - src-barnshaw-2025-pmc12607626
  - metpo-METPO-1000701
  - wave2-remediation-rereview
- assessment_id: assay-sulfate-reduction-srb-batch-assay
  area: evidence
  topic: Anaerobic batch turbidimetric-sulfate and methylene-blue-sulfide sulfate-reduction
    (SRB) assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec11, xml:#Sec12, xml:#Sec13,
    xml:#Sec14, xml:#Sec4, xml:#Sec6, xml:#Sec8, xml:#Sec9) and pinned METPO (METPO:1000802
    (MEASURES_PHENOTYPE), METPO:2000017 (TESTS_PREDICATE), METPO:2000008 (TESTS_PREDICATE),
    METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''mg SO4^2-·g TVS^-1·day^-1''), 1 sourced control block(s), explicit cmmmech gap,
    source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:sulfate-reduction-srb-batch-assay
  evidence_ids:
  - src-natale-2026-pmc13830476
  - metpo-METPO-1000802
  - metpo-METPO-2000017
  - metpo-METPO-2000008
  - metpo-METPO-2000202
  - wave2-remediation-rereview
- assessment_id: assay-surface-desiccation-survival-cfu-assay
  area: evidence
  topic: Controlled 31% RH glass-coverslip long-term bacterial desiccation survival
    CFU assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2b, xml:#s2l, xml:#s3h)
    and pinned METPO (explicit metpo research gap): operational method, measurement
    readout (unit ''CFU per coverslip''), explicit controls research gap, explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:surface-desiccation-survival-cfu-assay
  evidence_ids:
  - src-antunes-2011-pmc3148234
  - wave2-remediation-rereview
- assessment_id: assay-tellurite-enzymatic-reduction-500nm-assay
  area: evidence
  topic: Cell-free extract NADH/NADPH-dependent potassium tellurite (K2TeO3) 500 nm
    reduction assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec11, xml:#Sec12, xml:#Sec13,
    xml:#Sec14, xml:#Sec4, xml:#Sec5, xml:#Sec9) and pinned METPO (METPO:2000017 (TESTS_PREDICATE),
    METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''U''), 2 sourced control block(s), explicit cmmmech gap, source license, and
    study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:tellurite-enzymatic-reduction-500nm-assay
  evidence_ids:
  - src-orizola-2020-pmc7260758
  - metpo-METPO-2000017
  - metpo-METPO-2000302
  - wave2-remediation-rereview
- assessment_id: assay-tween-80-calcium-opacity-lipase-assay
  area: evidence
  topic: Tween 80 calcium-chloride agar opacity lipase/esterase assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec20, xml:#Sec21, xml:#Sec25,
    xml:#Sec28, xml:#Sec3, xml:#Sec7) and pinned METPO (METPO:2000013 (TESTS_PREDICATE),
    METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''%''), 2 sourced control block(s), explicit cmmmech gap, source license, and
    study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:tween-80-calcium-opacity-lipase-assay
  evidence_ids:
  - src-mahfouz-2026-pmc13451190
  - metpo-METPO-2000013
  - metpo-METPO-2000302
  - wave2-remediation-rereview
- assessment_id: assay-wet-heat-spore-d-value-inactivation-assay
  area: evidence
  topic: Thermostatic water-bath thermal-death-tube wet-heat spore D-value and z-value
    inactivation assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2.1, xml:#sec2.2,
    xml:#sec2.3, xml:#sec2.4, xml:#sec2.5, xml:#sec2.6, xml:#sec3.1, xml:#sec3.2,
    xml:#sec3.3) and pinned METPO (explicit metpo research gap): operational method,
    measurement readout (unit ''min''), 1 sourced control block(s), explicit cmmmech
    gap, source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:wet-heat-spore-d-value-inactivation-assay
  evidence_ids:
  - src-evelyn-2021-pmc8221884
  - wave2-remediation-rereview
- assessment_id: wave2-provenance-history-and-polarity-audit
  area: provenance
  topic: Wave 2 source digests, licenses, AST polarity corrections, and append-only
    history
  outcome: supported
  summary: All 60 new Wave 2 source projections match exact catalogue SHA-256 digests
    and raw XML <permissions>; all 7 AST METPO:2000064/2000065 polarity inversions,
    8 METPO overclaims, and 24 verbatim XML/locator issues were remediated through
    54 append-only assaymech new-history EDIT transactions and independently re-verified.
  target_ids:
  - AssayMech:abts-spectrophotometric-laccase-assay
  - AssayMech:acc-deaminase-dnph-colorimetric-assay
  - AssayMech:acetylene-block-n2o-denitrification-assay
  - AssayMech:adler-capillary-chemotaxis-assay
  - AssayMech:aerobic-methanotrophy-headspace-gc-assay
  - AssayMech:ahl-chromobacterium-cv026-biosensor-assay
  - AssayMech:arginine-dihydrolase-mineral-oil-assay
  - AssayMech:autoaggregation-spectrophotometric-assay
  - AssayMech:auxotrophy-minimal-medium-rescue-assay
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  - AssayMech:bacteriocin-cfs-agar-well-diffusion-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  - AssayMech:bile-esculin-azide-agar-assay
  - AssayMech:birchwood-xylan-congo-red-xylanase-assay
  - AssayMech:candida-serum-germ-tube-assay
  - AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay
  - AssayMech:clark-electrode-oxygen-respiration-assay
  - AssayMech:colloidal-chitin-lugols-chitinase-assay
  - AssayMech:congo-red-rdar-colony-biofilm-assay
  - AssayMech:dapi-epifluorescence-total-cell-count-assay
  - AssayMech:dna-gc-content-hplc-nucleoside-assay
  - AssayMech:egg-yolk-mcclung-toabe-lecithinase-assay
  - AssayMech:endospore-germination-od600-kinetics-assay
  - AssayMech:eps-phenol-sulfuric-microplate-assay
  - AssayMech:esbl-combination-disk-confirmation-assay
  - AssayMech:etest-gradient-strip-mic-assay
  - AssayMech:fame-midi-gc-chemotaxonomy-assay
  - AssayMech:filter-mating-conjugation-frequency-assay
  - AssayMech:flow-cytometry-pi-viability-assay
  - AssayMech:ftir-biotyper-whole-cell-typing-assay
  - AssayMech:gravimetric-dry-cell-weight-od600-assay
  - AssayMech:hungate-roll-tube-anaerobic-isolation-assay
  - AssayMech:hydrocarbon-degradation-2-6-dcpip-assay
  - AssayMech:hydrogenotrophic-methanogenesis-gc-assay
  - AssayMech:hypermucoviscosity-string-test-assay
  - AssayMech:inorganic-sulfur-disproportionation-assay
  - AssayMech:isothermal-microcalorimetry-tam-growth-assay
  - AssayMech:l-asparaginase-phenol-red-plate-assay
  - AssayMech:maldi-tof-blood-culture-identification-assay
  - AssayMech:mbec-calgary-peg-biofilm-assay
  - AssayMech:mcim-ecim-carbapenemase-inactivation-assay
  - AssayMech:natural-competence-transformation-frequency-assay
  - AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay
  - AssayMech:novobiocin-disk-susceptibility-assay
  - AssayMech:o129-vibriostatic-disk-susceptibility-assay
  - AssayMech:optochin-disk-susceptibility-assay
  - AssayMech:phage-adsorption-rate-kinetics-assay
  - AssayMech:phage-one-step-growth-burst-size-assay
  - AssayMech:phb-crotonic-acid-uv-235nm-assay
  - AssayMech:pnpp-acid-phosphatase-colorimetric-assay
  - AssayMech:pseudomonas-pyocyanin-chloroform-extraction-assay
  - AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay
  - AssayMech:simulated-gastric-intestinal-acid-bile-survival-assay
  - AssayMech:sodium-phytate-cobalt-chloride-phytase-assay
  - AssayMech:sole-nitrogen-source-minimal-growth-assay
  - AssayMech:subsurface-agar-stab-twitching-motility-assay
  - AssayMech:sulfate-reduction-srb-batch-assay
  - AssayMech:surface-desiccation-survival-cfu-assay
  - AssayMech:tellurite-enzymatic-reduction-500nm-assay
  - AssayMech:tween-80-calcium-opacity-lipase-assay
  - AssayMech:wet-heat-spore-d-value-inactivation-assay
  evidence_ids:
  - rights-and-history-audit-2d93b4f
  - wave2-remediation-rereview
  - native-gate-2d93b4f
findings: []
actions: []
boundary_decisions:
- action: retain
  target_ids:
  - AssayMech:esbl-combination-disk-confirmation-assay
  - AssayMech:etest-gradient-strip-mic-assay
  - AssayMech:mcim-ecim-carbapenemase-inactivation-assay
  - AssayMech:mbec-calgary-peg-biofilm-assay
  - AssayMech:novobiocin-disk-susceptibility-assay
  - AssayMech:o129-vibriostatic-disk-susceptibility-assay
  - AssayMech:optochin-disk-susceptibility-assay
  rationale: Distinct antimicrobial susceptibility and phenotypic resistance mechanisms
    (ESBL clavulanate synergy, continuous gradient Etest strip MIC, mCIM/eCIM carbapenemase
    inactivation, Calgary peg MBEC biofilm eradication, and taxonomic diagnostic disks
    for novobiocin, vibriostatic O/129, and optochin), all normalized to accurate
    METPO:2000064 (tolerates = resistance) / METPO:2000065 (does not tolerate = susceptibility)
    polarity.
  evidence_ids:
  - metpo-METPO-2000064
  - metpo-METPO-2000065
  - wave2-remediation-rereview
- action: retain
  target_ids:
  - AssayMech:nitrocefin-ampc-betalactamase-kinetic-assay
  - AssayMech:hypermucoviscosity-string-test-assay
  rationale: Retained with narrowed operational scope and explicit metpo research
    gaps after removing unsupported METPO groundings (cell-free recombinant AmpC nitrocefin
    inhibitor assay has no whole-cell tolerance METPO class; hypermucoviscosity string
    test measures colony viscosity/stretch rather than capsule microscopy presence).
  evidence_ids:
  - src-mailhot-2026-pmc13523501
  - src-zerouki-2021-pmc8317367
  - wave2-remediation-rereview
- action: retain
  target_ids:
  - AssayMech:aerobic-methanotrophy-headspace-gc-assay
  - AssayMech:hydrogenotrophic-methanogenesis-gc-assay
  - AssayMech:sulfate-reduction-srb-batch-assay
  - AssayMech:chemolithotrophic-sulfur-oxidation-ic-assay
  - AssayMech:inorganic-sulfur-disproportionation-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  - AssayMech:acetylene-block-n2o-denitrification-assay
  rationale: Non-overlapping biogeochemical redox and gas-metabolism assays spanning
    CH4 oxidation, H2/CO2 methanogenesis, sulfate reduction, thiosulfate/sulfur oxidation,
    inorganic sulfur disproportionation, nitrification, and acetylene-block N2O denitrification,
    each narrowed to strictly measured chemical/gas endpoints.
  evidence_ids:
  - src-butarelli-2026-pmc12911358
  - src-tucci-2025-pmc12418360
  - src-youssef-2024-pmc11003902
  - src-sackett-2026-pmc13488337
  - src-lehtovirta-morley-2016-pmc4830249
- action: retain
  target_ids:
  - AssayMech:fame-midi-gc-chemotaxonomy-assay
  - AssayMech:respiratory-quinone-hplc-chemotaxonomy-assay
  - AssayMech:dna-gc-content-hplc-nucleoside-assay
  - AssayMech:maldi-tof-blood-culture-identification-assay
  - AssayMech:ftir-biotyper-whole-cell-typing-assay
  rationale: 'Distinct analytical chemotaxonomy and biophysical typing modalities:
    GC fatty-acid methyl esters, HPLC respiratory quinone profiling, HPLC nucleoside
    DNA G+C mol%, MALDI-TOF ribosomal protein MS, and FTIR whole-cell vibrational
    spectroscopy.'
  evidence_ids:
  - src-zeng-2021-pmc7844134
  - src-la-scola-2009-pmc2777307
  - src-aja-macaya-2026-pmc13556242
- action: retain
  target_ids:
  - AssayMech:phage-adsorption-rate-kinetics-assay
  - AssayMech:phage-one-step-growth-burst-size-assay
  - AssayMech:filter-mating-conjugation-frequency-assay
  - AssayMech:natural-competence-transformation-frequency-assay
  rationale: 'Distinct phage lifecycle and horizontal gene transfer endpoints: reversible/irreversible
    phage adsorption rate constant k, one-step latent period and burst size, cell-contact
    plasmid conjugation frequency, and cell-free DNA natural transformation frequency.'
  evidence_ids:
  - src-lo-scrudato-2012-pmc3380833
  - wave2-remediation-rereview
limitations:
- Full coverage applies to the 154 explicitly declared targets (61 Wave 2 microbiology
  operational assays + 93 METPO inventory rows) at commit 2d93b4f.
- Operational assay records capture specific primary-study methods and stated limitations
  rather than universal inter-laboratory standardization, detection limits, or organism-level
  phenotypes.
- External supplementary files and cited third-party guidelines (e.g., CLSI, EUCAST,
  MIDI Sherlock library inserts, Bruker Biotyper SOPs) were not fetched beyond the
  60 retained primary PMC JATS XML articles; deferred parameters remain explicit research_gaps.
- One informational minor wording observation noted by the re-reviewer on tween-80-calcium-opacity-lipase-assay
  (PMC13451190 xml:#Sec28 prints '1/4 and 1/2 MIC' while '3.125 mg/mL' is derived
  from 1/2 * 6.25 mg/mL in Sec3) does not affect scientific accuracy or pass status.
- All 60 cited Wave 2 primary XML files are durably imported into the local private
  literature store (/Users/marcin/Literature via literature ingest --defer, exit 2)
  and retained in gitignored .temp/agy-20261210-microbio/wave2/xml/, while Google
  Drive synchronization failed in the current session (literature sync exit 1; publication
  pending retry).
- Hosted GitHub CI and final merge authorization remain separate user-owned release
  gates; this review does not merge the branch.
notes:
- Three fresh-context independent adversarial reviewers audited the initial 61 Wave
  2 records verbatim against raw PMC JATS XMLs and pinned METPO, surfacing 7 Blocker
  AST METPO polarity inversions, 42 Major findings, and 84 Minor findings.
- Remediation applied 54 append-only assaymech new-history --action EDIT transactions,
  updated 39 source projections and curation/source-catalogue.json SHA-256 digests,
  fixed curation/sources/garcia-2026-pmc13040789.json section title ('2,6-DCPIP assay'),
  and rebuilt curation/metpo-role-inventory.json (93 rows).
- A fourth fresh-context independent read-only re-reviewer verified 7/7 Blocker resolutions,
  42/42 Major resolutions, 0/122 projection digest mismatches, and 0/115 history sidecar
  mismatches at commit 2d93b4f.
- Previous review bundles (20261109T025518Z-independent-initial-assay-seed and 20261210T074202Z-independent-microbio-assay-cohort)
  remain byte-for-byte intact.
related_reviews:
- repository: CultureBotAI/AssayMech
  review_id: 20261210T074202Z-independent-microbio-assay-cohort
  relationship: extends_microbiology_cohort_wave2
tags:
- microbiology
- wave-2
- operational-assays
- independent-review
- adversarial-rereview
- scientific-review
- bounded-selection
```
