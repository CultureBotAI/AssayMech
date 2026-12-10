# Independent adversarial scientific review of the 49-assay Wave 3 microbiology cohort and 104-row METPO inventory

- Review: 20261210T170248Z-independent-microbio-wave3-cohort
- Repository: CultureBotAI/AssayMech
- Started UTC: 2026-12-10T16:05:00Z
- Finished UTC: 2026-12-10T17:02:48Z
- Reviewer: Independent four-agent read-only adversarial review and re-review panel (Gemini 4 Neon) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 49 Wave 3 operational microbiology characterization assays (backed by 49 unique primary CC-BY PMC JATS XML articles: 48 CC-BY-4.0 and 1 CC-BY-3.0) and all 104 rows of curation/metpo-role-inventory.json were independently audited against raw XMLs and pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f. All 19 Major findings (sub-field evidence locator bindings, cross-section bleeds, S0003/Sec13/s4-10 section retentions, 1% Tween20 stock dilution correction, METPO:2000043 removal from methylotrophic-methanol-sole-carbon-growth-assay, undefined +/- dispersion metric disclosures, and chromate Table 3 count correction) and actionable Minor findings were remediated via 41 append-only assaymech new-history EDIT transactions and verified resolved by an independent read-only re-reviewer at commit c6a4d40 (0 Blockers, 0 residual Majors, 197/197 valid records, 300 passing tests, 198 static site pages, zero duplicates across 197 records, and all 22 governed artifacts unchanged).

## Scope And Provenance

All 49 newly added Wave 3 operational microbiology characterization assay records plus all 104 rows of the final bounded METPO role inventory at commit c6a4d40, audited together with all 49 Wave 3 primary JATS XML sources, source projections, append-only history sidecars, updated documentation, and seed_audit.py / test_seed_evidence.py gates.

Selection: All 49 Wave 3 data/assays/*.yaml records added after commit 877cb7b plus /rows/0 through /rows/103 in curation/metpo-role-inventory.json at commit c6a4d40.
Coverage: full; 153 reviewed / 153 in the declared population.
Source: git_commit at Git base c6a4d406fe4ac00dc1594d67ef355471a8baafee.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| AssayMech:agar-dilution-mic-assay | data/assays/agar-dilution-mic-assay.yaml | maintained | CLSI agar dilution minimum inhibitory concentration (MIC) assay |
| AssayMech:ames-salmonella-reverse-mutation-assay | data/assays/ames-salmonella-reverse-mutation-assay.yaml | maintained | Ames Salmonella typhimurium histidine reverse mutation pre-incubation plate assay (OECD 471) |
| AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay | data/assays/anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay.yaml | maintained | Anaerobic stationary-phase hydrogenogenic CO oxidation headspace GC-TCD assay |
| AssayMech:anammox-15n-isotope-pairing-gc-irms-assay | data/assays/anammox-15n-isotope-pairing-gc-irms-assay.yaml | maintained | 15N isotope-pairing Exetainer GC/IRMS anaerobic ammonium oxidation (anammox) assay |
| AssayMech:antifungal-broth-microdilution-mic-assay | data/assays/antifungal-broth-microdilution-mic-assay.yaml | maintained | Modified CLSI M27-A4 yeast-phase antifungal broth microdilution MIC assay |
| AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay | data/assays/aspergillus-cell-free-4-mug-beta-glucuronidase-assay.yaml | maintained | Fungal cell-free extract 4-MUG fluorometric beta-glucuronidase (GUS) reporter assay |
| AssayMech:bioelectrochemical-chronoamperometry-eet-assay | data/assays/bioelectrochemical-chronoamperometry-eet-assay.yaml | maintained | Three-electrode bioelectrochemical chronoamperometry and turnover cyclic voltammetry extracellular electron transfer (EET) assay |
| AssayMech:biofilm-persister-biphasic-time-kill-assay | data/assays/biofilm-persister-biphasic-time-kill-assay.yaml | maintained | Biofilm-associated antibiotic persister biphasic time-kill CFU assay |
| AssayMech:calcofluor-white-fungal-cell-wall-stain-assay | data/assays/calcofluor-white-fungal-cell-wall-stain-assay.yaml | maintained | Calcofluor White fluorescence microscopy fungal cell wall integrity stain assay |
| AssayMech:carba-np-colorimetric-carbapenemase-assay | data/assays/carba-np-colorimetric-carbapenemase-assay.yaml | maintained | CarbAcineto NP rapid colorimetric imipenem-hydrolysis carbapenemase assay |
| AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay | data/assays/cefoxitin-disk-diffusion-mrsa-screen-assay.yaml | maintained | Cefoxitin 30 ug disc diffusion MRSA susceptibility screening assay |
| AssayMech:chemostat-steady-state-exopolymer-yield-assay | data/assays/chemostat-steady-state-exopolymer-yield-assay.yaml | maintained | Stirred-tank chemostat steady-state biomass, substrate consumption, and exopolymer yield assay |
| AssayMech:chromate-reduction-diphenylcarbazide-assay | data/assays/chromate-reduction-diphenylcarbazide-assay.yaml | maintained | 1,5-Diphenylcarbazide (DPC) colorimetric hexavalent chromium [Cr(VI)] reduction assay |
| AssayMech:clsm-live-dead-biofilm-3d-architecture-assay | data/assays/clsm-live-dead-biofilm-3d-architecture-assay.yaml | maintained | Confocal laser scanning microscopy (CLSM) SYTO 9/PI 3D biofilm architecture assay |
| AssayMech:coaggregation-spectrophotometric-assay | data/assays/coaggregation-spectrophotometric-assay.yaml | maintained | Spectrophotometric bacterial co-aggregation sedimentation assay |
| AssayMech:cobalt60-gamma-radiation-cfu-survival-assay | data/assays/cobalt60-gamma-radiation-cfu-survival-assay.yaml | maintained | Cobalt-60 gamma ionizing radiation CFU survival and D10 assay |
| AssayMech:d-zone-inducible-clindamycin-resistance-assay | data/assays/d-zone-inducible-clindamycin-resistance-assay.yaml | maintained | Erythromycin-clindamycin D-zone inducible clindamycin resistance disk diffusion assay |
| AssayMech:dual-boncat-click-translational-activity-assay | data/assays/dual-boncat-click-translational-activity-assay.yaml | maintained | Bio-orthogonal non-canonical amino acid tagging (dual-BONCAT) click-chemistry translational activity assay |
| AssayMech:dual-culture-antifungal-antagonism-plate-assay | data/assays/dual-culture-antifungal-antagonism-plate-assay.yaml | maintained | Four-point dual-culture plate confrontation antifungal antagonism assay |
| AssayMech:elastin-congo-red-elastase-assay | data/assays/elastin-congo-red-elastase-assay.yaml | maintained | Elastin-Congo red (ECR) spectrophotometric elastase activity assay |
| AssayMech:epithelial-cell-adhesion-cfu-assay | data/assays/epithelial-cell-adhesion-cfu-assay.yaml | maintained | Caco-2 intestinal epithelial cell bacterial adhesion Triton X-100 lysis CFU assay |
| AssayMech:fibrin-plate-fibrinolytic-assay | data/assays/fibrin-plate-fibrinolytic-assay.yaml | maintained | Thrombin-clotted bovine fibrin-agarose plate fibrinolytic clearing assay |
| AssayMech:galleria-mellonella-larvae-virulence-survival-assay | data/assays/galleria-mellonella-larvae-virulence-survival-assay.yaml | maintained | Galleria mellonella larva hemocoel injection Kaplan-Meier virulence survival assay |
| AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay | data/assays/h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay.yaml | maintained | Pressurized H2/CO2 and CO/CO2 anaerobic serum-bottle acetogenesis HPLC-RID assay |
| AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay | data/assays/hcr-fish-epifluorescence-cell-enumeration-assay.yaml | maintained | Hybridization chain reaction fluorescence in situ hybridization (HCR-FISH) epifluorescence microbial detection and enumeration assay |
| AssayMech:hoechst-33342-polyphosphate-fluorometric-assay | data/assays/hoechst-33342-polyphosphate-fluorometric-assay.yaml | maintained | Hoechst 33342 (NucBlue) 96-well fluorometric intracellular polyphosphate assay |
| AssayMech:luria-delbruck-fluctuation-mutation-rate-assay | data/assays/luria-delbruck-fluctuation-mutation-rate-assay.yaml | maintained | Luria-Delbrück fluctuation spontaneous mutation rate and mutant-screening assay |
| AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay | data/assays/manganese-lignin-peroxidase-spectrophotometric-assay.yaml | maintained | Crude-supernatant manganese peroxidase (2,6-DMP) and lignin peroxidase (veratryl alcohol) spectrophotometric assay |
| AssayMech:manganese-oxidation-leucoberbelin-blue-assay | data/assays/manganese-oxidation-leucoberbelin-blue-assay.yaml | maintained | Leucoberbelin blue (LBB) colorimetric Mn(II) oxidation assay |
| AssayMech:methylotrophic-methanol-sole-carbon-growth-assay | data/assays/methylotrophic-methanol-sole-carbon-growth-assay.yaml | maintained | Methylotrophic yeast buffered minimal methanol growth-kinetics and HPLC-RI substrate-consumption assay |
| AssayMech:microaerobic-iron-oxidation-gradient-tube-assay | data/assays/microaerobic-iron-oxidation-gradient-tube-assay.yaml | maintained | FeS-plug semi-solid gradient-tube microaerobic Fe(II) oxidation MPN assay |
| AssayMech:mitomycin-c-prophage-induction-plaque-assay | data/assays/mitomycin-c-prophage-induction-plaque-assay.yaml | maintained | Mitomycin C SOS prophage induction and double-layer indicator plaque assay |
| AssayMech:nile-red-pha-granule-fluorescence-assay | data/assays/nile-red-pha-granule-fluorescence-assay.yaml | maintained | Nile red whole-cell microplate fluorometric polyhydroxyalkanoate (PHA) granule screening assay |
| AssayMech:pairwise-relative-fitness-competition-assay | data/assays/pairwise-relative-fitness-competition-assay.yaml | maintained | Pairwise serial-transfer solid-agar competitive relative fitness (Malthusian-parameter) assay |
| AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay | data/assays/peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay.yaml | maintained | Cell-wall peptidoglycan acid-hydrolysis TLC diamino-acid chemotaxonomy assay |
| AssayMech:phage-spot-host-range-eop-assay | data/assays/phage-spot-host-range-eop-assay.yaml | maintained | Bacteriophage spot-on-the-lawn host-range and efficiency of plating (EOP) assay |
| AssayMech:phage-transduction-frequency-cfu-pfu-assay | data/assays/phage-transduction-frequency-cfu-pfu-assay.yaml | maintained | Bacteriophage phi11 generalized and comparative transduction frequency assay |
| AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay | data/assays/phototrophic-anaerobic-light-aerobic-dark-growth-assay.yaml | maintained | Phototrophic anaerobic-light versus aerobic-dark growth and starvation-survival assay |
| AssayMech:pma-viability-qpcr-ddpcr-assay | data/assays/pma-viability-qpcr-ddpcr-assay.yaml | maintained | Propidium monoazide (PMA) viability qPCR and triplex droplet digital PCR assay |
| AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay | data/assays/polar-lipid-2d-tlc-chemotaxonomy-assay.yaml | maintained | Two-dimensional thin-layer chromatography (2D-TLC) cellular polar lipid chemotaxonomy assay |
| AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay | data/assays/scfa-organic-acid-fermentation-hplc-rid-assay.yaml | maintained | Anaerobic fermentation short-chain fatty acid and organic acid HPLC-RID assay |
| AssayMech:slide-coagulase-clumping-factor-assay | data/assays/slide-coagulase-clumping-factor-assay.yaml | maintained | Slide coagulase (clumping factor / bound coagulase) rabbit-plasma agglutination assay |
| AssayMech:sole-sulfur-source-minimal-growth-assay | data/assays/sole-sulfur-source-minimal-growth-assay.yaml | maintained | Sole-sulfur-source defined minimal-medium automated growth curve assay |
| AssayMech:split-plate-volatile-antagonism-assay | data/assays/split-plate-volatile-antagonism-assay.yaml | maintained | Bicameral split-plate microbial volatile organic compound (VOC) antifungal antagonism assay |
| AssayMech:syntrophic-propionate-methanogenesis-coculture-assay | data/assays/syntrophic-propionate-methanogenesis-coculture-assay.yaml | maintained | Anaerobic syntrophic propionate-oxidizing methanogenic coculture HPLC/GC-TCD assay |
| AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay | data/assays/vibrio-fischeri-lux-bioluminescence-luminometry-assay.yaml | maintained | Vibrio fischeri lux-operon endogenous bioluminescence luminometry and microplate assay |
| AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay | data/assays/vibrio-harveyi-bb170-ai2-bioluminescence-bioassay.yaml | maintained | Vibrio harveyi BB170 autoinducer-2 (AI-2) cell-free supernatant bioluminescence bioassay |
| AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay | data/assays/xtt-menadione-tetrazolium-metabolic-activity-assay.yaml | maintained | XTT-menadione 96-well tetrazolium formazan cellular metabolic-activity assay |
| AssayMech:zinc-oxide-agar-solubilization-plate-assay | data/assays/zinc-oxide-agar-solubilization-plate-assay.yaml | maintained | Insoluble zinc oxide (ZnO) agar halo-clearance solubilization index assay |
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
| selection:METPO:1000805 | curation/metpo-role-inventory.json # /rows/22 | snapshot_row | Electron transfer |
| selection:METPO:1000806 | curation/metpo-role-inventory.json # /rows/23 | snapshot_row | Disproportionation |
| selection:METPO:1000844 | curation/metpo-role-inventory.json # /rows/24 | snapshot_row | Methanogenesis |
| selection:METPO:1000845 | curation/metpo-role-inventory.json # /rows/25 | snapshot_row | Acetogenesis |
| selection:METPO:1000870 | curation/metpo-role-inventory.json # /rows/26 | snapshot_row | sporulation |
| selection:METPO:1000871 | curation/metpo-role-inventory.json # /rows/27 | snapshot_row | spore forming |
| selection:METPO:1000872 | curation/metpo-role-inventory.json # /rows/28 | snapshot_row | non-spore forming |
| selection:METPO:1000881 | curation/metpo-role-inventory.json # /rows/29 | snapshot_row | cell length |
| selection:METPO:1000882 | curation/metpo-role-inventory.json # /rows/30 | snapshot_row | cell width |
| selection:METPO:1002005 | curation/metpo-role-inventory.json # /rows/31 | snapshot_row | Fermentation |
| selection:METPO:1002006 | curation/metpo-role-inventory.json # /rows/32 | snapshot_row | Syntrophy |
| selection:METPO:1003000 | curation/metpo-role-inventory.json # /rows/33 | snapshot_row | pH growth preference |
| selection:METPO:1003021 | curation/metpo-role-inventory.json # /rows/34 | snapshot_row | pigmentation |
| selection:METPO:1004000 | curation/metpo-role-inventory.json # /rows/35 | snapshot_row | pathogenic to host |
| selection:METPO:1004002 | curation/metpo-role-inventory.json # /rows/36 | snapshot_row | animal pathogen |
| selection:METPO:1004003 | curation/metpo-role-inventory.json # /rows/37 | snapshot_row | plant pathogen |
| selection:METPO:1004004 | curation/metpo-role-inventory.json # /rows/38 | snapshot_row | human pathogen |
| selection:METPO:1005001 | curation/metpo-role-inventory.json # /rows/39 | snapshot_row | nitrification |
| selection:METPO:1005010 | curation/metpo-role-inventory.json # /rows/40 | snapshot_row | indole test |
| selection:METPO:1005011 | curation/metpo-role-inventory.json # /rows/41 | snapshot_row | indole test positive |
| selection:METPO:1005012 | curation/metpo-role-inventory.json # /rows/42 | snapshot_row | indole test negative |
| selection:METPO:1005013 | curation/metpo-role-inventory.json # /rows/43 | snapshot_row | methyl red test |
| selection:METPO:1005014 | curation/metpo-role-inventory.json # /rows/44 | snapshot_row | methyl red test positive |
| selection:METPO:1005015 | curation/metpo-role-inventory.json # /rows/45 | snapshot_row | methyl red test negative |
| selection:METPO:1005016 | curation/metpo-role-inventory.json # /rows/46 | snapshot_row | Voges-Proskauer test |
| selection:METPO:1005017 | curation/metpo-role-inventory.json # /rows/47 | snapshot_row | Voges-Proskauer test positive |
| selection:METPO:1005018 | curation/metpo-role-inventory.json # /rows/48 | snapshot_row | Voges-Proskauer test negative |
| selection:METPO:1005025 | curation/metpo-role-inventory.json # /rows/49 | snapshot_row | hemolysis |
| selection:METPO:1005026 | curation/metpo-role-inventory.json # /rows/50 | snapshot_row | hemolytic |
| selection:METPO:1005027 | curation/metpo-role-inventory.json # /rows/51 | snapshot_row | non-hemolytic |
| selection:METPO:1005038 | curation/metpo-role-inventory.json # /rows/52 | snapshot_row | denitrification |
| selection:METPO:1005039 | curation/metpo-role-inventory.json # /rows/53 | snapshot_row | nitrogen fixation |
| selection:METPO:1007005 | curation/metpo-role-inventory.json # /rows/54 | snapshot_row | flagellar arrangement |
| selection:METPO:1007062 | curation/metpo-role-inventory.json # /rows/55 | snapshot_row | colony morphology |
| selection:METPO:1007070 | curation/metpo-role-inventory.json # /rows/56 | snapshot_row | pressure tolerance |
| selection:METPO:1007072 | curation/metpo-role-inventory.json # /rows/57 | snapshot_row | radiation tolerance |
| selection:METPO:1007073 | curation/metpo-role-inventory.json # /rows/58 | snapshot_row | osmotic tolerance |
| selection:METPO:1007074 | curation/metpo-role-inventory.json # /rows/59 | snapshot_row | metal tolerance |
| selection:METPO:1007076 | curation/metpo-role-inventory.json # /rows/60 | snapshot_row | capsule presence |
| selection:METPO:1007077 | curation/metpo-role-inventory.json # /rows/61 | snapshot_row | biofilm formation capability |
| selection:METPO:1007080 | curation/metpo-role-inventory.json # /rows/62 | snapshot_row | catalase test |
| selection:METPO:1007081 | curation/metpo-role-inventory.json # /rows/63 | snapshot_row | oxidase test |
| selection:METPO:1007082 | curation/metpo-role-inventory.json # /rows/64 | snapshot_row | urease test |
| selection:METPO:1007083 | curation/metpo-role-inventory.json # /rows/65 | snapshot_row | catalase positive |
| selection:METPO:1007084 | curation/metpo-role-inventory.json # /rows/66 | snapshot_row | catalase negative |
| selection:METPO:1007085 | curation/metpo-role-inventory.json # /rows/67 | snapshot_row | oxidase positive |
| selection:METPO:1007086 | curation/metpo-role-inventory.json # /rows/68 | snapshot_row | oxidase negative |
| selection:METPO:1007087 | curation/metpo-role-inventory.json # /rows/69 | snapshot_row | urease positive |
| selection:METPO:1007088 | curation/metpo-role-inventory.json # /rows/70 | snapshot_row | urease negative |
| selection:METPO:1007089 | curation/metpo-role-inventory.json # /rows/71 | snapshot_row | coagulase activity |
| selection:METPO:1007090 | curation/metpo-role-inventory.json # /rows/72 | snapshot_row | coagulase positive |
| selection:METPO:1007091 | curation/metpo-role-inventory.json # /rows/73 | snapshot_row | coagulase negative |
| selection:METPO:1007092 | curation/metpo-role-inventory.json # /rows/74 | snapshot_row | xerophilic phenotype |
| selection:METPO:2000002 | curation/metpo-role-inventory.json # /rows/75 | snapshot_row | assimilates |
| selection:METPO:2000003 | curation/metpo-role-inventory.json # /rows/76 | snapshot_row | builds acid from |
| selection:METPO:2000004 | curation/metpo-role-inventory.json # /rows/77 | snapshot_row | builds base from |
| selection:METPO:2000005 | curation/metpo-role-inventory.json # /rows/78 | snapshot_row | builds gas from |
| selection:METPO:2000006 | curation/metpo-role-inventory.json # /rows/79 | snapshot_row | uses as carbon source |
| selection:METPO:2000007 | curation/metpo-role-inventory.json # /rows/80 | snapshot_row | degrades |
| selection:METPO:2000008 | curation/metpo-role-inventory.json # /rows/81 | snapshot_row | uses as electron acceptor |
| selection:METPO:2000009 | curation/metpo-role-inventory.json # /rows/82 | snapshot_row | uses as electron donor |
| selection:METPO:2000010 | curation/metpo-role-inventory.json # /rows/83 | snapshot_row | uses as energy source |
| selection:METPO:2000011 | curation/metpo-role-inventory.json # /rows/84 | snapshot_row | ferments |
| selection:METPO:2000012 | curation/metpo-role-inventory.json # /rows/85 | snapshot_row | uses for growth |
| selection:METPO:2000013 | curation/metpo-role-inventory.json # /rows/86 | snapshot_row | hydrolyzes |
| selection:METPO:2000014 | curation/metpo-role-inventory.json # /rows/87 | snapshot_row | uses as nitrogen source |
| selection:METPO:2000016 | curation/metpo-role-inventory.json # /rows/88 | snapshot_row | oxidizes |
| selection:METPO:2000017 | curation/metpo-role-inventory.json # /rows/89 | snapshot_row | reduces |
| selection:METPO:2000018 | curation/metpo-role-inventory.json # /rows/90 | snapshot_row | requires for growth |
| selection:METPO:2000019 | curation/metpo-role-inventory.json # /rows/91 | snapshot_row | uses for respiration |
| selection:METPO:2000020 | curation/metpo-role-inventory.json # /rows/92 | snapshot_row | uses as sulfur source |
| selection:METPO:2000043 | curation/metpo-role-inventory.json # /rows/93 | snapshot_row | uses for aerobic growth |
| selection:METPO:2000049 | curation/metpo-role-inventory.json # /rows/94 | snapshot_row | uses for anaerobic growth |
| selection:METPO:2000051 | curation/metpo-role-inventory.json # /rows/95 | snapshot_row | uses for anaerobic growth with light |
| selection:METPO:2000064 | curation/metpo-role-inventory.json # /rows/96 | snapshot_row | tolerates |
| selection:METPO:2000065 | curation/metpo-role-inventory.json # /rows/97 | snapshot_row | does not tolerate |
| selection:METPO:2000200 | curation/metpo-role-inventory.json # /rows/98 | snapshot_row | disproportionates |
| selection:METPO:2000202 | curation/metpo-role-inventory.json # /rows/99 | snapshot_row | produces |
| selection:METPO:2000210 | curation/metpo-role-inventory.json # /rows/100 | snapshot_row | accumulates |
| selection:METPO:2000302 | curation/metpo-role-inventory.json # /rows/101 | snapshot_row | shows activity of |
| selection:METPO:2000517 | curation/metpo-role-inventory.json # /rows/102 | snapshot_row | grows in |
| selection:METPO:2000601 | curation/metpo-role-inventory.json # /rows/103 | snapshot_row | denitrifies |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native lint, schema, records, seed audit, and pytest gate | passed | True | AssayMech:agar-dilution-mic-assay, AssayMech:ames-salmonella-reverse-mutation-assay, AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay, AssayMech:anammox-15n-isotope-pairing-gc-irms-assay, AssayMech:antifungal-broth-microdilution-mic-assay, AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay, AssayMech:bioelectrochemical-chronoamperometry-eet-assay, AssayMech:biofilm-persister-biphasic-time-kill-assay, AssayMech:calcofluor-white-fungal-cell-wall-stain-assay, AssayMech:carba-np-colorimetric-carbapenemase-assay, AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay, AssayMech:chemostat-steady-state-exopolymer-yield-assay, AssayMech:chromate-reduction-diphenylcarbazide-assay, AssayMech:clsm-live-dead-biofilm-3d-architecture-assay, AssayMech:coaggregation-spectrophotometric-assay, AssayMech:cobalt60-gamma-radiation-cfu-survival-assay, AssayMech:d-zone-inducible-clindamycin-resistance-assay, AssayMech:dual-boncat-click-translational-activity-assay, AssayMech:dual-culture-antifungal-antagonism-plate-assay, AssayMech:elastin-congo-red-elastase-assay, AssayMech:epithelial-cell-adhesion-cfu-assay, AssayMech:fibrin-plate-fibrinolytic-assay, AssayMech:galleria-mellonella-larvae-virulence-survival-assay, AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay, AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay, AssayMech:hoechst-33342-polyphosphate-fluorometric-assay, AssayMech:luria-delbruck-fluctuation-mutation-rate-assay, AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay, AssayMech:manganese-oxidation-leucoberbelin-blue-assay, AssayMech:methylotrophic-methanol-sole-carbon-growth-assay, AssayMech:microaerobic-iron-oxidation-gradient-tube-assay, AssayMech:mitomycin-c-prophage-induction-plaque-assay, AssayMech:nile-red-pha-granule-fluorescence-assay, AssayMech:pairwise-relative-fitness-competition-assay, AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay, AssayMech:phage-spot-host-range-eop-assay, AssayMech:phage-transduction-frequency-cfu-pfu-assay, AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay, AssayMech:pma-viability-qpcr-ddpcr-assay, AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay, AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay, AssayMech:slide-coagulase-clumping-factor-assay, AssayMech:sole-sulfur-source-minimal-growth-assay, AssayMech:split-plate-volatile-antagonism-assay, AssayMech:syntrophic-propionate-methanogenesis-coculture-assay, AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay, AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay, AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay, AssayMech:zinc-oxide-agar-solubilization-plate-assay, selection:METPO:1000127, selection:METPO:1000429, selection:METPO:1000430, selection:METPO:1000431, selection:METPO:1000432, selection:METPO:1000531, selection:METPO:1000532, selection:METPO:1000533, selection:METPO:1000601, selection:METPO:1000613, selection:METPO:1000629, selection:METPO:1000631, selection:METPO:1000666, selection:METPO:1000697, selection:METPO:1000698, selection:METPO:1000699, selection:METPO:1000700, selection:METPO:1000701, selection:METPO:1000702, selection:METPO:1000703, selection:METPO:1000801, selection:METPO:1000802, selection:METPO:1000805, selection:METPO:1000806, selection:METPO:1000844, selection:METPO:1000845, selection:METPO:1000870, selection:METPO:1000871, selection:METPO:1000872, selection:METPO:1000881, selection:METPO:1000882, selection:METPO:1002005, selection:METPO:1002006, selection:METPO:1003000, selection:METPO:1003021, selection:METPO:1004000, selection:METPO:1004002, selection:METPO:1004003, selection:METPO:1004004, selection:METPO:1005001, selection:METPO:1005010, selection:METPO:1005011, selection:METPO:1005012, selection:METPO:1005013, selection:METPO:1005014, selection:METPO:1005015, selection:METPO:1005016, selection:METPO:1005017, selection:METPO:1005018, selection:METPO:1005025, selection:METPO:1005026, selection:METPO:1005027, selection:METPO:1005038, selection:METPO:1005039, selection:METPO:1007005, selection:METPO:1007062, selection:METPO:1007070, selection:METPO:1007072, selection:METPO:1007073, selection:METPO:1007074, selection:METPO:1007076, selection:METPO:1007077, selection:METPO:1007080, selection:METPO:1007081, selection:METPO:1007082, selection:METPO:1007083, selection:METPO:1007084, selection:METPO:1007085, selection:METPO:1007086, selection:METPO:1007087, selection:METPO:1007088, selection:METPO:1007089, selection:METPO:1007090, selection:METPO:1007091, selection:METPO:1007092, selection:METPO:2000002, selection:METPO:2000003, selection:METPO:2000004, selection:METPO:2000005, selection:METPO:2000006, selection:METPO:2000007, selection:METPO:2000008, selection:METPO:2000009, selection:METPO:2000010, selection:METPO:2000011, selection:METPO:2000012, selection:METPO:2000013, selection:METPO:2000014, selection:METPO:2000016, selection:METPO:2000017, selection:METPO:2000018, selection:METPO:2000019, selection:METPO:2000020, selection:METPO:2000043, selection:METPO:2000049, selection:METPO:2000051, selection:METPO:2000064, selection:METPO:2000065, selection:METPO:2000200, selection:METPO:2000202, selection:METPO:2000210, selection:METPO:2000302, selection:METPO:2000517, selection:METPO:2000601 | ruff passed, assaymech validate passed 197 records, seed_audit returned 197/104/171/4, pytest 300 passed and 3 skipped. |
| Governed vendored artifact sync verification | passed | True | AssayMech:agar-dilution-mic-assay, AssayMech:ames-salmonella-reverse-mutation-assay, AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay, AssayMech:anammox-15n-isotope-pairing-gc-irms-assay, AssayMech:antifungal-broth-microdilution-mic-assay, AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay, AssayMech:bioelectrochemical-chronoamperometry-eet-assay, AssayMech:biofilm-persister-biphasic-time-kill-assay, AssayMech:calcofluor-white-fungal-cell-wall-stain-assay, AssayMech:carba-np-colorimetric-carbapenemase-assay, AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay, AssayMech:chemostat-steady-state-exopolymer-yield-assay, AssayMech:chromate-reduction-diphenylcarbazide-assay, AssayMech:clsm-live-dead-biofilm-3d-architecture-assay, AssayMech:coaggregation-spectrophotometric-assay, AssayMech:cobalt60-gamma-radiation-cfu-survival-assay, AssayMech:d-zone-inducible-clindamycin-resistance-assay, AssayMech:dual-boncat-click-translational-activity-assay, AssayMech:dual-culture-antifungal-antagonism-plate-assay, AssayMech:elastin-congo-red-elastase-assay, AssayMech:epithelial-cell-adhesion-cfu-assay, AssayMech:fibrin-plate-fibrinolytic-assay, AssayMech:galleria-mellonella-larvae-virulence-survival-assay, AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay, AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay, AssayMech:hoechst-33342-polyphosphate-fluorometric-assay, AssayMech:luria-delbruck-fluctuation-mutation-rate-assay, AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay, AssayMech:manganese-oxidation-leucoberbelin-blue-assay, AssayMech:methylotrophic-methanol-sole-carbon-growth-assay, AssayMech:microaerobic-iron-oxidation-gradient-tube-assay, AssayMech:mitomycin-c-prophage-induction-plaque-assay, AssayMech:nile-red-pha-granule-fluorescence-assay, AssayMech:pairwise-relative-fitness-competition-assay, AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay, AssayMech:phage-spot-host-range-eop-assay, AssayMech:phage-transduction-frequency-cfu-pfu-assay, AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay, AssayMech:pma-viability-qpcr-ddpcr-assay, AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay, AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay, AssayMech:slide-coagulase-clumping-factor-assay, AssayMech:sole-sulfur-source-minimal-growth-assay, AssayMech:split-plate-volatile-antagonism-assay, AssayMech:syntrophic-propionate-methanogenesis-coculture-assay, AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay, AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay, AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay, AssayMech:zinc-oxide-agar-solubilization-plate-assay, selection:METPO:1000127, selection:METPO:1000429, selection:METPO:1000430, selection:METPO:1000431, selection:METPO:1000432, selection:METPO:1000531, selection:METPO:1000532, selection:METPO:1000533, selection:METPO:1000601, selection:METPO:1000613, selection:METPO:1000629, selection:METPO:1000631, selection:METPO:1000666, selection:METPO:1000697, selection:METPO:1000698, selection:METPO:1000699, selection:METPO:1000700, selection:METPO:1000701, selection:METPO:1000702, selection:METPO:1000703, selection:METPO:1000801, selection:METPO:1000802, selection:METPO:1000805, selection:METPO:1000806, selection:METPO:1000844, selection:METPO:1000845, selection:METPO:1000870, selection:METPO:1000871, selection:METPO:1000872, selection:METPO:1000881, selection:METPO:1000882, selection:METPO:1002005, selection:METPO:1002006, selection:METPO:1003000, selection:METPO:1003021, selection:METPO:1004000, selection:METPO:1004002, selection:METPO:1004003, selection:METPO:1004004, selection:METPO:1005001, selection:METPO:1005010, selection:METPO:1005011, selection:METPO:1005012, selection:METPO:1005013, selection:METPO:1005014, selection:METPO:1005015, selection:METPO:1005016, selection:METPO:1005017, selection:METPO:1005018, selection:METPO:1005025, selection:METPO:1005026, selection:METPO:1005027, selection:METPO:1005038, selection:METPO:1005039, selection:METPO:1007005, selection:METPO:1007062, selection:METPO:1007070, selection:METPO:1007072, selection:METPO:1007073, selection:METPO:1007074, selection:METPO:1007076, selection:METPO:1007077, selection:METPO:1007080, selection:METPO:1007081, selection:METPO:1007082, selection:METPO:1007083, selection:METPO:1007084, selection:METPO:1007085, selection:METPO:1007086, selection:METPO:1007087, selection:METPO:1007088, selection:METPO:1007089, selection:METPO:1007090, selection:METPO:1007091, selection:METPO:1007092, selection:METPO:2000002, selection:METPO:2000003, selection:METPO:2000004, selection:METPO:2000005, selection:METPO:2000006, selection:METPO:2000007, selection:METPO:2000008, selection:METPO:2000009, selection:METPO:2000010, selection:METPO:2000011, selection:METPO:2000012, selection:METPO:2000013, selection:METPO:2000014, selection:METPO:2000016, selection:METPO:2000017, selection:METPO:2000018, selection:METPO:2000019, selection:METPO:2000020, selection:METPO:2000043, selection:METPO:2000049, selection:METPO:2000051, selection:METPO:2000064, selection:METPO:2000065, selection:METPO:2000200, selection:METPO:2000202, selection:METPO:2000210, selection:METPO:2000302, selection:METPO:2000517, selection:METPO:2000601 | All 22 governed artifacts matched the pinned claw revision. |
| Template decisions and workflow profile validation | passed | True | AssayMech:agar-dilution-mic-assay, AssayMech:ames-salmonella-reverse-mutation-assay, AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay, AssayMech:anammox-15n-isotope-pairing-gc-irms-assay, AssayMech:antifungal-broth-microdilution-mic-assay, AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay, AssayMech:bioelectrochemical-chronoamperometry-eet-assay, AssayMech:biofilm-persister-biphasic-time-kill-assay, AssayMech:calcofluor-white-fungal-cell-wall-stain-assay, AssayMech:carba-np-colorimetric-carbapenemase-assay, AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay, AssayMech:chemostat-steady-state-exopolymer-yield-assay, AssayMech:chromate-reduction-diphenylcarbazide-assay, AssayMech:clsm-live-dead-biofilm-3d-architecture-assay, AssayMech:coaggregation-spectrophotometric-assay, AssayMech:cobalt60-gamma-radiation-cfu-survival-assay, AssayMech:d-zone-inducible-clindamycin-resistance-assay, AssayMech:dual-boncat-click-translational-activity-assay, AssayMech:dual-culture-antifungal-antagonism-plate-assay, AssayMech:elastin-congo-red-elastase-assay, AssayMech:epithelial-cell-adhesion-cfu-assay, AssayMech:fibrin-plate-fibrinolytic-assay, AssayMech:galleria-mellonella-larvae-virulence-survival-assay, AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay, AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay, AssayMech:hoechst-33342-polyphosphate-fluorometric-assay, AssayMech:luria-delbruck-fluctuation-mutation-rate-assay, AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay, AssayMech:manganese-oxidation-leucoberbelin-blue-assay, AssayMech:methylotrophic-methanol-sole-carbon-growth-assay, AssayMech:microaerobic-iron-oxidation-gradient-tube-assay, AssayMech:mitomycin-c-prophage-induction-plaque-assay, AssayMech:nile-red-pha-granule-fluorescence-assay, AssayMech:pairwise-relative-fitness-competition-assay, AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay, AssayMech:phage-spot-host-range-eop-assay, AssayMech:phage-transduction-frequency-cfu-pfu-assay, AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay, AssayMech:pma-viability-qpcr-ddpcr-assay, AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay, AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay, AssayMech:slide-coagulase-clumping-factor-assay, AssayMech:sole-sulfur-source-minimal-growth-assay, AssayMech:split-plate-volatile-antagonism-assay, AssayMech:syntrophic-propionate-methanogenesis-coculture-assay, AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay, AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay, AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay, AssayMech:zinc-oxide-agar-solubilization-plate-assay, selection:METPO:1000127, selection:METPO:1000429, selection:METPO:1000430, selection:METPO:1000431, selection:METPO:1000432, selection:METPO:1000531, selection:METPO:1000532, selection:METPO:1000533, selection:METPO:1000601, selection:METPO:1000613, selection:METPO:1000629, selection:METPO:1000631, selection:METPO:1000666, selection:METPO:1000697, selection:METPO:1000698, selection:METPO:1000699, selection:METPO:1000700, selection:METPO:1000701, selection:METPO:1000702, selection:METPO:1000703, selection:METPO:1000801, selection:METPO:1000802, selection:METPO:1000805, selection:METPO:1000806, selection:METPO:1000844, selection:METPO:1000845, selection:METPO:1000870, selection:METPO:1000871, selection:METPO:1000872, selection:METPO:1000881, selection:METPO:1000882, selection:METPO:1002005, selection:METPO:1002006, selection:METPO:1003000, selection:METPO:1003021, selection:METPO:1004000, selection:METPO:1004002, selection:METPO:1004003, selection:METPO:1004004, selection:METPO:1005001, selection:METPO:1005010, selection:METPO:1005011, selection:METPO:1005012, selection:METPO:1005013, selection:METPO:1005014, selection:METPO:1005015, selection:METPO:1005016, selection:METPO:1005017, selection:METPO:1005018, selection:METPO:1005025, selection:METPO:1005026, selection:METPO:1005027, selection:METPO:1005038, selection:METPO:1005039, selection:METPO:1007005, selection:METPO:1007062, selection:METPO:1007070, selection:METPO:1007072, selection:METPO:1007073, selection:METPO:1007074, selection:METPO:1007076, selection:METPO:1007077, selection:METPO:1007080, selection:METPO:1007081, selection:METPO:1007082, selection:METPO:1007083, selection:METPO:1007084, selection:METPO:1007085, selection:METPO:1007086, selection:METPO:1007087, selection:METPO:1007088, selection:METPO:1007089, selection:METPO:1007090, selection:METPO:1007091, selection:METPO:1007092, selection:METPO:2000002, selection:METPO:2000003, selection:METPO:2000004, selection:METPO:2000005, selection:METPO:2000006, selection:METPO:2000007, selection:METPO:2000008, selection:METPO:2000009, selection:METPO:2000010, selection:METPO:2000011, selection:METPO:2000012, selection:METPO:2000013, selection:METPO:2000014, selection:METPO:2000016, selection:METPO:2000017, selection:METPO:2000018, selection:METPO:2000019, selection:METPO:2000020, selection:METPO:2000043, selection:METPO:2000049, selection:METPO:2000051, selection:METPO:2000064, selection:METPO:2000065, selection:METPO:2000200, selection:METPO:2000202, selection:METPO:2000210, selection:METPO:2000302, selection:METPO:2000517, selection:METPO:2000601 | Template status=current and inert workflow profile valid. |
| Static catalogue build and integrity verification | passed | True | AssayMech:agar-dilution-mic-assay, AssayMech:ames-salmonella-reverse-mutation-assay, AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay, AssayMech:anammox-15n-isotope-pairing-gc-irms-assay, AssayMech:antifungal-broth-microdilution-mic-assay, AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay, AssayMech:bioelectrochemical-chronoamperometry-eet-assay, AssayMech:biofilm-persister-biphasic-time-kill-assay, AssayMech:calcofluor-white-fungal-cell-wall-stain-assay, AssayMech:carba-np-colorimetric-carbapenemase-assay, AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay, AssayMech:chemostat-steady-state-exopolymer-yield-assay, AssayMech:chromate-reduction-diphenylcarbazide-assay, AssayMech:clsm-live-dead-biofilm-3d-architecture-assay, AssayMech:coaggregation-spectrophotometric-assay, AssayMech:cobalt60-gamma-radiation-cfu-survival-assay, AssayMech:d-zone-inducible-clindamycin-resistance-assay, AssayMech:dual-boncat-click-translational-activity-assay, AssayMech:dual-culture-antifungal-antagonism-plate-assay, AssayMech:elastin-congo-red-elastase-assay, AssayMech:epithelial-cell-adhesion-cfu-assay, AssayMech:fibrin-plate-fibrinolytic-assay, AssayMech:galleria-mellonella-larvae-virulence-survival-assay, AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay, AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay, AssayMech:hoechst-33342-polyphosphate-fluorometric-assay, AssayMech:luria-delbruck-fluctuation-mutation-rate-assay, AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay, AssayMech:manganese-oxidation-leucoberbelin-blue-assay, AssayMech:methylotrophic-methanol-sole-carbon-growth-assay, AssayMech:microaerobic-iron-oxidation-gradient-tube-assay, AssayMech:mitomycin-c-prophage-induction-plaque-assay, AssayMech:nile-red-pha-granule-fluorescence-assay, AssayMech:pairwise-relative-fitness-competition-assay, AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay, AssayMech:phage-spot-host-range-eop-assay, AssayMech:phage-transduction-frequency-cfu-pfu-assay, AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay, AssayMech:pma-viability-qpcr-ddpcr-assay, AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay, AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay, AssayMech:slide-coagulase-clumping-factor-assay, AssayMech:sole-sulfur-source-minimal-growth-assay, AssayMech:split-plate-volatile-antagonism-assay, AssayMech:syntrophic-propionate-methanogenesis-coculture-assay, AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay, AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay, AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay, AssayMech:zinc-oxide-agar-solubilization-plate-assay | Built 198 pages for 197 assay records with valid bound file hashes and local links/fragments. |

## Scientific And Domain Assessments

### GC content (METPO:1000127) selection role

grounding: supported. Targets: selection:METPO:1000127.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### GC low (METPO:1000429) selection role

grounding: supported. Targets: selection:METPO:1000429.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### GC mid1 (METPO:1000430) selection role

grounding: supported. Targets: selection:METPO:1000430.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### GC mid2 (METPO:1000431) selection role

grounding: supported. Targets: selection:METPO:1000431.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### GC high (METPO:1000432) selection role

grounding: supported. Targets: selection:METPO:1000432.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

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

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### gram negative (METPO:1000699) selection role

grounding: supported. Targets: selection:METPO:1000699.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### gram variable (METPO:1000700) selection role

grounding: supported. Targets: selection:METPO:1000700.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### motility (METPO:1000701) selection role

grounding: supported. Targets: selection:METPO:1000701.

Verified METPO class grounded via MEASURES_PHENOTYPE to 4 operational assay(s) with symmetric seed_ids enforcement.

### motile (METPO:1000702) selection role

grounding: supported. Targets: selection:METPO:1000702.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### non motile (METPO:1000703) selection role

grounding: supported. Targets: selection:METPO:1000703.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### Aerobic respiration (METPO:1000801) selection role

grounding: supported. Targets: selection:METPO:1000801.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### Anaerobic respiration (METPO:1000802) selection role

grounding: supported. Targets: selection:METPO:1000802.

Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s) with symmetric seed_ids enforcement.

### Electron transfer (METPO:1000805) selection role

grounding: supported. Targets: selection:METPO:1000805.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### Disproportionation (METPO:1000806) selection role

grounding: supported. Targets: selection:METPO:1000806.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### Methanogenesis (METPO:1000844) selection role

grounding: supported. Targets: selection:METPO:1000844.

Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s) with symmetric seed_ids enforcement.

### Acetogenesis (METPO:1000845) selection role

grounding: supported. Targets: selection:METPO:1000845.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### sporulation (METPO:1000870) selection role

grounding: supported. Targets: selection:METPO:1000870.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### spore forming (METPO:1000871) selection role

grounding: supported. Targets: selection:METPO:1000871.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### non-spore forming (METPO:1000872) selection role

grounding: supported. Targets: selection:METPO:1000872.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### cell length (METPO:1000881) selection role

grounding: supported. Targets: selection:METPO:1000881.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### cell width (METPO:1000882) selection role

grounding: supported. Targets: selection:METPO:1000882.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### Fermentation (METPO:1002005) selection role

grounding: supported. Targets: selection:METPO:1002005.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### Syntrophy (METPO:1002006) selection role

grounding: supported. Targets: selection:METPO:1002006.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### pH growth preference (METPO:1003000) selection role

grounding: supported. Targets: selection:METPO:1003000.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### pigmentation (METPO:1003021) selection role

grounding: supported. Targets: selection:METPO:1003021.

Verified METPO class grounded via MEASURES_PHENOTYPE to 3 operational assay(s) with symmetric seed_ids enforcement.

### pathogenic to host (METPO:1004000) selection role

grounding: supported. Targets: selection:METPO:1004000.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### animal pathogen (METPO:1004002) selection role

grounding: supported. Targets: selection:METPO:1004002.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### plant pathogen (METPO:1004003) selection role

grounding: supported. Targets: selection:METPO:1004003.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### human pathogen (METPO:1004004) selection role

grounding: supported. Targets: selection:METPO:1004004.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### nitrification (METPO:1005001) selection role

grounding: supported. Targets: selection:METPO:1005001.

Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s) with symmetric seed_ids enforcement.

### indole test (METPO:1005010) selection role

grounding: supported. Targets: selection:METPO:1005010.

Verified named METPO assay class grounding both its ontology assay concept and its distinct sourced operational realization.

### indole test positive (METPO:1005011) selection role

grounding: supported. Targets: selection:METPO:1005011.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### indole test negative (METPO:1005012) selection role

grounding: supported. Targets: selection:METPO:1005012.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### methyl red test (METPO:1005013) selection role

grounding: supported. Targets: selection:METPO:1005013.

Verified named METPO assay class grounding both its ontology assay concept and its distinct sourced operational realization.

### methyl red test positive (METPO:1005014) selection role

grounding: supported. Targets: selection:METPO:1005014.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### methyl red test negative (METPO:1005015) selection role

grounding: supported. Targets: selection:METPO:1005015.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### Voges-Proskauer test (METPO:1005016) selection role

grounding: supported. Targets: selection:METPO:1005016.

Verified named METPO assay class grounding both its ontology assay concept and its distinct sourced operational realization.

### Voges-Proskauer test positive (METPO:1005017) selection role

grounding: supported. Targets: selection:METPO:1005017.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### Voges-Proskauer test negative (METPO:1005018) selection role

grounding: supported. Targets: selection:METPO:1005018.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### hemolysis (METPO:1005025) selection role

grounding: supported. Targets: selection:METPO:1005025.

Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s) with symmetric seed_ids enforcement.

### hemolytic (METPO:1005026) selection role

grounding: supported. Targets: selection:METPO:1005026.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### non-hemolytic (METPO:1005027) selection role

grounding: supported. Targets: selection:METPO:1005027.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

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

Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s) with symmetric seed_ids enforcement.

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

Verified METPO class grounded via MEASURES_PHENOTYPE to 4 operational assay(s) with symmetric seed_ids enforcement.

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

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### catalase negative (METPO:1007084) selection role

grounding: supported. Targets: selection:METPO:1007084.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### oxidase positive (METPO:1007085) selection role

grounding: supported. Targets: selection:METPO:1007085.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### oxidase negative (METPO:1007086) selection role

grounding: supported. Targets: selection:METPO:1007086.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### urease positive (METPO:1007087) selection role

grounding: supported. Targets: selection:METPO:1007087.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### urease negative (METPO:1007088) selection role

grounding: supported. Targets: selection:METPO:1007088.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### coagulase activity (METPO:1007089) selection role

grounding: supported. Targets: selection:METPO:1007089.

Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s) with symmetric seed_ids enforcement.

### coagulase positive (METPO:1007090) selection role

grounding: supported. Targets: selection:METPO:1007090.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

### coagulase negative (METPO:1007091) selection role

grounding: supported. Targets: selection:METPO:1007091.

Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids and zero record citations across all 197 records.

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

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational assay(s) with symmetric seed_ids enforcement.

### degrades (METPO:2000007) selection role

grounding: supported. Targets: selection:METPO:2000007.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational assay(s) with symmetric seed_ids enforcement.

### uses as electron acceptor (METPO:2000008) selection role

grounding: supported. Targets: selection:METPO:2000008.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 3 operational assay(s) with symmetric seed_ids enforcement.

### uses as electron donor (METPO:2000009) selection role

grounding: supported. Targets: selection:METPO:2000009.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 5 operational assay(s) with symmetric seed_ids enforcement.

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

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 25 operational assay(s) with symmetric seed_ids enforcement.

### uses as nitrogen source (METPO:2000014) selection role

grounding: supported. Targets: selection:METPO:2000014.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### oxidizes (METPO:2000016) selection role

grounding: supported. Targets: selection:METPO:2000016.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 11 operational assay(s) with symmetric seed_ids enforcement.

### reduces (METPO:2000017) selection role

grounding: supported. Targets: selection:METPO:2000017.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 8 operational assay(s) with symmetric seed_ids enforcement.

### requires for growth (METPO:2000018) selection role

grounding: supported. Targets: selection:METPO:2000018.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### uses for respiration (METPO:2000019) selection role

grounding: supported. Targets: selection:METPO:2000019.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational assay(s) with symmetric seed_ids enforcement.

### uses as sulfur source (METPO:2000020) selection role

grounding: supported. Targets: selection:METPO:2000020.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### uses for aerobic growth (METPO:2000043) selection role

grounding: supported. Targets: selection:METPO:2000043.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### uses for anaerobic growth (METPO:2000049) selection role

grounding: supported. Targets: selection:METPO:2000049.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 2 operational assay(s) with symmetric seed_ids enforcement.

### uses for anaerobic growth with light (METPO:2000051) selection role

grounding: supported. Targets: selection:METPO:2000051.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### tolerates (METPO:2000064) selection role

grounding: supported. Targets: selection:METPO:2000064.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 18 operational assay(s) with symmetric seed_ids enforcement.

### does not tolerate (METPO:2000065) selection role

grounding: supported. Targets: selection:METPO:2000065.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 18 operational assay(s) with symmetric seed_ids enforcement.

### disproportionates (METPO:2000200) selection role

grounding: supported. Targets: selection:METPO:2000200.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### produces (METPO:2000202) selection role

grounding: supported. Targets: selection:METPO:2000202.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 27 operational assay(s) with symmetric seed_ids enforcement.

### accumulates (METPO:2000210) selection role

grounding: supported. Targets: selection:METPO:2000210.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 5 operational assay(s) with symmetric seed_ids enforcement.

### shows activity of (METPO:2000302) selection role

grounding: supported. Targets: selection:METPO:2000302.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 31 operational assay(s) with symmetric seed_ids enforcement.

### grows in (METPO:2000517) selection role

grounding: supported. Targets: selection:METPO:2000517.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 5 operational assay(s) with symmetric seed_ids enforcement.

### denitrifies (METPO:2000601) selection role

grounding: supported. Targets: selection:METPO:2000601.

Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational assay(s) with symmetric seed_ids enforcement.

### CLSI agar dilution minimum inhibitory concentration (MIC) assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:agar-dilution-mic-assay.

Independently audited against raw JATS XML (xml:#s2-5, xml:#s4-10, xml:#s4-12-1) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit 'μg/mL'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Ames Salmonella typhimurium histidine reverse mutation pre-incubation plate assay (OECD 471) scientific and provenance fidelity

evidence: supported. Targets: AssayMech:ames-salmonella-reverse-mutation-assay.

Independently audited against raw JATS XML (xml:#sec1-10915818231215692, xml:#sec10-10915818231215692, xml:#sec4-10915818231215692) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'revertant colonies/plate'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Anaerobic stationary-phase hydrogenogenic CO oxidation headspace GC-TCD assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay.

Independently audited against raw JATS XML (xml:#sec13, xml:#sec15, xml:#sec16, xml:#sec5, xml:#sec8) and pinned METPO (METPO:2000016 (TESTS_PREDICATE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mmol'), 3 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### 15N isotope-pairing Exetainer GC/IRMS anaerobic ammonium oxidation (anammox) assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:anammox-15n-isotope-pairing-gc-irms-assay.

Independently audited against raw JATS XML (xml:#s2c, xml:#s2d, xml:#s3c1, xml:#s3d1, xml:#s4a) and pinned METPO (METPO:2000016 (TESTS_PREDICATE), METPO:2000017 (TESTS_PREDICATE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit 'nmol N L^-1 d^-1'), 3 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Modified CLSI M27-A4 yeast-phase antifungal broth microdilution MIC assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:antifungal-broth-microdilution-mic-assay.

Independently audited against raw JATS XML (xml:#s2-3, xml:#s2-4, xml:#s2-5, xml:#s2-6, xml:#s3-1, xml:#s3-2, xml:#s4) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit 'μg/mL'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Fungal cell-free extract 4-MUG fluorometric beta-glucuronidase (GUS) reporter assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay.

Independently audited against raw JATS XML (xml:#Sec11, xml:#Sec12, xml:#Sec15, xml:#Sec3, xml:#Sec4) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000013 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Three-electrode bioelectrochemical chronoamperometry and turnover cyclic voltammetry extracellular electron transfer (EET) assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:bioelectrochemical-chronoamperometry-eet-assay.

Independently audited against raw JATS XML (xml:#sec2.1, xml:#sec2.2, xml:#sec2.3, xml:#sec2.4, xml:#sec2.5, xml:#sec2.6, xml:#sec3.1, xml:#sec3.2, xml:#sec4) and pinned METPO (METPO:1000805 (MEASURES_PHENOTYPE), METPO:2000009 (TESTS_PREDICATE), METPO:2000008 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mA'), 3 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Biofilm-associated antibiotic persister biphasic time-kill CFU assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:biofilm-persister-biphasic-time-kill-assay.

Independently audited against raw JATS XML (xml:#s2-6, xml:#s2-7, xml:#s3-6, xml:#s4-10, xml:#s4-9) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'CFU/mL'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Calcofluor White fluorescence microscopy fungal cell wall integrity stain assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:calcofluor-white-fungal-cell-wall-stain-assay.

Independently audited against raw JATS XML (xml:#Sec11, xml:#Sec17, xml:#Sec20, xml:#Sec22, xml:#Sec3, xml:#Sec5) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### CarbAcineto NP rapid colorimetric imipenem-hydrolysis carbapenemase assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:carba-np-colorimetric-carbapenemase-assay.

Independently audited against raw JATS XML (xml:#Sec12, xml:#Sec13, xml:#Sec14, xml:#Sec3, xml:#Sec5, xml:#Sec8) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000013 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Cefoxitin 30 ug disc diffusion MRSA susceptibility screening assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay.

Independently audited against raw JATS XML (xml:#Sec15, xml:#Sec16, xml:#Sec3, xml:#Sec4, xml:#Sec5, xml:#Sec6, xml:#Sec8) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mm'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Stirred-tank chemostat steady-state biomass, substrate consumption, and exopolymer yield assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:chemostat-steady-state-exopolymer-yield-assay.

Independently audited against raw JATS XML (xml:#sec2dot1-microorganisms-08-01935, xml:#sec2dot2-microorganisms-08-01935, xml:#sec2dot3-microorganisms-08-01935, xml:#sec3dot1-microorganisms-08-01935, xml:#sec4-microorganisms-08-01935) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### 1,5-Diphenylcarbazide (DPC) colorimetric hexavalent chromium [Cr(VI)] reduction assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:chromate-reduction-diphenylcarbazide-assay.

Independently audited against raw JATS XML (xml:#sec2.1, xml:#sec2.3, xml:#sec2.4, xml:#sec2.5, xml:#sec2.9, xml:#sec3.1, xml:#sec3.2, xml:#sec3.3, xml:#sec3.5, xml:#sec3.6, xml:#sec3.7, xml:#sec3.8, xml:#sec4) and pinned METPO (METPO:2000017 (TESTS_PREDICATE)): operational method, measurement readout (unit '%'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Confocal laser scanning microscopy (CLSM) SYTO 9/PI 3D biofilm architecture assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:clsm-live-dead-biofilm-3d-architecture-assay.

Independently audited against raw JATS XML (xml:#s0002-s2001, xml:#s0002-s2002, xml:#s0002-s2007, xml:#s0002-s2008, xml:#s0003-s2002, xml:#s0004) and pinned METPO (METPO:1007077 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Spectrophotometric bacterial co-aggregation sedimentation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:coaggregation-spectrophotometric-assay.

Independently audited against raw JATS XML (xml:#sec2dot1-microorganisms-10-02515, xml:#sec2dot2-microorganisms-10-02515, xml:#sec2dot2dot2-microorganisms-10-02515, xml:#sec2dot2dot3-microorganisms-10-02515, xml:#sec2dot8-microorganisms-10-02515, xml:#sec3dot1dot2-microorganisms-10-02515, xml:#sec3dot1dot3-microorganisms-10-02515, xml:#sec4-microorganisms-10-02515) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit '%'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Cobalt-60 gamma ionizing radiation CFU survival and D10 assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:cobalt60-gamma-radiation-cfu-survival-assay.

Independently audited against raw JATS XML (xml:#Sec15, xml:#Sec17, xml:#Sec3, xml:#Sec6, xml:#Sec7) and pinned METPO (METPO:1007072 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit 'Gy'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Erythromycin-clindamycin D-zone inducible clindamycin resistance disk diffusion assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:d-zone-inducible-clindamycin-resistance-assay.

Independently audited against raw JATS XML (xml:#S0002, xml:#S0003, xml:#S0004, xml:#S0005, xml:#S0006, xml:#S0007, xml:#S0012, xml:#S0013, xml:#S0016) and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Bio-orthogonal non-canonical amino acid tagging (dual-BONCAT) click-chemistry translational activity assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:dual-boncat-click-translational-activity-assay.

Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-2, xml:#s2-3, xml:#s2-4, xml:#s2-5, xml:#s3-1, xml:#s3-2, xml:#s3-3, xml:#s3-3-1, xml:#s3-3-2, xml:#s3-3-3, xml:#s3-4, xml:#s3-5, xml:#s3-6-1, xml:#s3-6-2) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Four-point dual-culture plate confrontation antifungal antagonism assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:dual-culture-antifungal-antagonism-plate-assay.

Independently audited against raw JATS XML (xml:#sec2dot2-microorganisms-14-00758, xml:#sec2dot5-microorganisms-14-00758, xml:#sec2dot9-microorganisms-14-00758, xml:#sec3dot1-microorganisms-14-00758, xml:#sec3dot3-microorganisms-14-00758) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit '%'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Elastin-Congo red (ECR) spectrophotometric elastase activity assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:elastin-congo-red-elastase-assay.

Independently audited against raw JATS XML (xml:#sec2-2, xml:#sec2-7-1, xml:#sec2-7-2, xml:#sec3-4, xml:#sec3-7) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Caco-2 intestinal epithelial cell bacterial adhesion Triton X-100 lysis CFU assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:epithelial-cell-adhesion-cfu-assay.

Independently audited against raw JATS XML (xml:#s2-3, xml:#s4-1, xml:#s4-13, xml:#s4-3, xml:#s4-9) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit '%'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Thrombin-clotted bovine fibrin-agarose plate fibrinolytic clearing assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:fibrin-plate-fibrinolytic-assay.

Independently audited against raw JATS XML (xml:#Sec11, xml:#Sec13, xml:#Sec15, xml:#Sec17, xml:#Sec18, xml:#Sec21, xml:#Sec6) and pinned METPO (METPO:2000013 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Galleria mellonella larva hemocoel injection Kaplan-Meier virulence survival assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:galleria-mellonella-larvae-virulence-survival-assay.

Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-6, xml:#s3-2, xml:#s4) and pinned METPO (METPO:1004000 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Pressurized H2/CO2 and CO/CO2 anaerobic serum-bottle acetogenesis HPLC-RID assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay.

Independently audited against raw JATS XML (xml:#Sec13, xml:#Sec14, xml:#Sec3, xml:#Sec7, xml:#Sec8) and pinned METPO (METPO:1000845 (MEASURES_PHENOTYPE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit 'g/l'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Hybridization chain reaction fluorescence in situ hybridization (HCR-FISH) epifluorescence microbial detection and enumeration assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay.

Independently audited against raw JATS XML (xml:#Sec10, xml:#Sec14, xml:#Sec15, xml:#Sec16, xml:#Sec17, xml:#Sec18, xml:#Sec19, xml:#Sec20, xml:#Sec4, xml:#Sec5, xml:#Sec7, xml:#Sec8, xml:#Sec9) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'cells/ml'), 3 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Hoechst 33342 (NucBlue) 96-well fluorometric intracellular polyphosphate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:hoechst-33342-polyphosphate-fluorometric-assay.

Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-18, xml:#s2-23, xml:#s2-24, xml:#s3-5, xml:#s3-6) and pinned METPO (METPO:2000210 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Luria-Delbrück fluctuation spontaneous mutation rate and mutant-screening assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:luria-delbruck-fluctuation-mutation-rate-assay.

Independently audited against raw JATS XML (xml:#sec003, xml:#sec006, xml:#sec011, xml:#sec013, xml:#sec021, xml:#sec023) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'per cell per division'), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Crude-supernatant manganese peroxidase (2,6-DMP) and lignin peroxidase (veratryl alcohol) spectrophotometric assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay.

Independently audited against raw JATS XML (xml:#s2-5, xml:#s3-1, xml:#s3-7) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000016 (TESTS_PREDICATE)): operational method, measurement readout (unit 'U L^-1'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Leucoberbelin blue (LBB) colorimetric Mn(II) oxidation assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:manganese-oxidation-leucoberbelin-blue-assay.

Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-3, xml:#s2-5, xml:#s3-2, xml:#s3-4, xml:#s3-5) and pinned METPO (METPO:2000016 (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Methylotrophic yeast buffered minimal methanol growth-kinetics and HPLC-RI substrate-consumption assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:methylotrophic-methanol-sole-carbon-growth-assay.

Independently audited against raw JATS XML (xml:#Sec14, xml:#Sec15, xml:#Sec16, xml:#Sec17, xml:#Sec18, xml:#Sec4, xml:#Sec5, xml:#Sec6, xml:#Sec7, xml:#Sec8) and pinned METPO (METPO:2000006 (TESTS_PREDICATE)): operational method, measurement readout (unit 'h^-1'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### FeS-plug semi-solid gradient-tube microaerobic Fe(II) oxidation MPN assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:microaerobic-iron-oxidation-gradient-tube-assay.

Independently audited against raw JATS XML (xml:#s2, xml:#s3, xml:#s4) and pinned METPO (METPO:2000016 (TESTS_PREDICATE)): operational method, measurement readout (unit 'cells per g wet wt'), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Mitomycin C SOS prophage induction and double-layer indicator plaque assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:mitomycin-c-prophage-induction-plaque-assay.

Independently audited against raw JATS XML (xml:#s003, xml:#s006, xml:#s012, xml:#s013, xml:#s016, xml:#s017) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Nile red whole-cell microplate fluorometric polyhydroxyalkanoate (PHA) granule screening assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:nile-red-pha-granule-fluorescence-assay.

Independently audited against raw JATS XML (xml:#sec005, xml:#sec007, xml:#sec019, xml:#sec020, xml:#sec021, xml:#sec022) and pinned METPO (METPO:2000210 (TESTS_PREDICATE)): operational method, measurement readout (unit 'RFU'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Pairwise serial-transfer solid-agar competitive relative fitness (Malthusian-parameter) assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:pairwise-relative-fitness-competition-assay.

Independently audited against raw JATS XML (xml:#sec015, xml:#sec016, xml:#sec022, xml:#sec036, xml:#sec037) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Cell-wall peptidoglycan acid-hydrolysis TLC diamino-acid chemotaxonomy assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay.

Independently audited against raw JATS XML (xml:#Sec4, xml:#Sec6, xml:#Sec7) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Bacteriophage spot-on-the-lawn host-range and efficiency of plating (EOP) assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:phage-spot-host-range-eop-assay.

Independently audited against raw JATS XML (xml:#s2-5, xml:#s4-1, xml:#s4-2, xml:#s4-9) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Bacteriophage phi11 generalized and comparative transduction frequency assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:phage-transduction-frequency-cfu-pfu-assay.

Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-2, xml:#s2-3, xml:#s2-4, xml:#s4-1, xml:#s4-3, xml:#s4-4, xml:#s4-5, xml:#s4-6) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'CFU/PFU'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Phototrophic anaerobic-light versus aerobic-dark growth and starvation-survival assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay.

Independently audited against raw JATS XML (xml:#s1, xml:#s2-1, xml:#s2-2, xml:#s2-3, xml:#s2-4, xml:#s2-5, xml:#s4-1, xml:#s4-2) and pinned METPO (METPO:2000051 (TESTS_PREDICATE), METPO:2000043 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Propidium monoazide (PMA) viability qPCR and triplex droplet digital PCR assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:pma-viability-qpcr-ddpcr-assay.

Independently audited against raw JATS XML (xml:#sec1, xml:#sec10, xml:#sec11, xml:#sec14, xml:#sec16, xml:#sec17, xml:#sec18, xml:#sec19, xml:#sec20, xml:#sec3, xml:#sec4, xml:#sec6, xml:#sec7, xml:#sec8, xml:#sec9) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit 'CFU/mL'), 3 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Two-dimensional thin-layer chromatography (2D-TLC) cellular polar lipid chemotaxonomy assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay.

Independently audited against raw JATS XML (xml:#s10, xml:#s2, xml:#s6, xml:#s7, xml:#s9) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Anaerobic fermentation short-chain fatty acid and organic acid HPLC-RID assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay.

Independently audited against raw JATS XML (xml:#Sec10, xml:#Sec11, xml:#Sec12, xml:#Sec13, xml:#Sec14, xml:#Sec3, xml:#Sec7) and pinned METPO (METPO:1002005 (MEASURES_PHENOTYPE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit 'mmol/gDW'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Slide coagulase (clumping factor / bound coagulase) rabbit-plasma agglutination assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:slide-coagulase-clumping-factor-assay.

Independently audited against raw JATS XML (xml:#s2, xml:#s3) and pinned METPO (METPO:1007089 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Sole-sulfur-source defined minimal-medium automated growth curve assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:sole-sulfur-source-minimal-growth-assay.

Independently audited against raw JATS XML (xml:#sec18, xml:#sec23, xml:#sec27, xml:#sec6) and pinned METPO (METPO:2000020 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Bicameral split-plate microbial volatile organic compound (VOC) antifungal antagonism assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:split-plate-volatile-antagonism-assay.

Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-3, xml:#s4-1, xml:#s4-3, xml:#s4-4, xml:#s4-5) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Anaerobic syntrophic propionate-oxidizing methanogenic coculture HPLC/GC-TCD assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:syntrophic-propionate-methanogenesis-coculture-assay.

Independently audited against raw JATS XML (xml:#FPar1, xml:#FPar2, xml:#FPar7, xml:#Sec4) and pinned METPO (METPO:1002006 (MEASURES_PHENOTYPE), METPO:1000844 (MEASURES_PHENOTYPE)): operational method, measurement readout (unit 'mM propionate day^-1'), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Vibrio fischeri lux-operon endogenous bioluminescence luminometry and microplate assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay.

Independently audited against raw JATS XML (xml:#Sec12, xml:#Sec24, xml:#Sec25, xml:#Sec5, xml:#Sec6, xml:#Sec7, xml:#Sec9) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Vibrio harveyi BB170 autoinducer-2 (AI-2) cell-free supernatant bioluminescence bioassay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay.

Independently audited against raw JATS XML (xml:#s1, xml:#s2-1, xml:#s2-2, xml:#s2-3, xml:#s3, xml:#s4, xml:#s4-6) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### XTT-menadione 96-well tetrazolium formazan cellular metabolic-activity assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay.

Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-3-11, xml:#s3-4, xml:#s4) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Insoluble zinc oxide (ZnO) agar halo-clearance solubilization index assay scientific and provenance fidelity

evidence: supported. Targets: AssayMech:zinc-oxide-agar-solubilization-plate-assay.

Independently audited against raw JATS XML (xml:#s2-3, xml:#s3-2, xml:#s4-2) and pinned METPO (explicit metpo research gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved source unit)), explicit controls research gap, explicit cmmmech gap, source license, and study limitations match primary source bytes post-remediation with zero unresolved Blocker or Major findings.

### Wave 3 source digests, licenses, corpus boundary uniqueness (197 records), and append-only history

provenance: supported. Targets: AssayMech:agar-dilution-mic-assay, AssayMech:ames-salmonella-reverse-mutation-assay, AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay, AssayMech:anammox-15n-isotope-pairing-gc-irms-assay, AssayMech:antifungal-broth-microdilution-mic-assay, AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay, AssayMech:bioelectrochemical-chronoamperometry-eet-assay, AssayMech:biofilm-persister-biphasic-time-kill-assay, AssayMech:calcofluor-white-fungal-cell-wall-stain-assay, AssayMech:carba-np-colorimetric-carbapenemase-assay, AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay, AssayMech:chemostat-steady-state-exopolymer-yield-assay, AssayMech:chromate-reduction-diphenylcarbazide-assay, AssayMech:clsm-live-dead-biofilm-3d-architecture-assay, AssayMech:coaggregation-spectrophotometric-assay, AssayMech:cobalt60-gamma-radiation-cfu-survival-assay, AssayMech:d-zone-inducible-clindamycin-resistance-assay, AssayMech:dual-boncat-click-translational-activity-assay, AssayMech:dual-culture-antifungal-antagonism-plate-assay, AssayMech:elastin-congo-red-elastase-assay, AssayMech:epithelial-cell-adhesion-cfu-assay, AssayMech:fibrin-plate-fibrinolytic-assay, AssayMech:galleria-mellonella-larvae-virulence-survival-assay, AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay, AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay, AssayMech:hoechst-33342-polyphosphate-fluorometric-assay, AssayMech:luria-delbruck-fluctuation-mutation-rate-assay, AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay, AssayMech:manganese-oxidation-leucoberbelin-blue-assay, AssayMech:methylotrophic-methanol-sole-carbon-growth-assay, AssayMech:microaerobic-iron-oxidation-gradient-tube-assay, AssayMech:mitomycin-c-prophage-induction-plaque-assay, AssayMech:nile-red-pha-granule-fluorescence-assay, AssayMech:pairwise-relative-fitness-competition-assay, AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay, AssayMech:phage-spot-host-range-eop-assay, AssayMech:phage-transduction-frequency-cfu-pfu-assay, AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay, AssayMech:pma-viability-qpcr-ddpcr-assay, AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay, AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay, AssayMech:slide-coagulase-clumping-factor-assay, AssayMech:sole-sulfur-source-minimal-growth-assay, AssayMech:split-plate-volatile-antagonism-assay, AssayMech:syntrophic-propionate-methanogenesis-coculture-assay, AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay, AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay, AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay, AssayMech:zinc-oxide-agar-solubilization-plate-assay.

All 49 new Wave 3 source projections match exact catalogue SHA-256 digests and raw XML &lt;permissions&gt; (48 CC-BY-4.0, 1 CC-BY-3.0); all 19 Major findings and actionable Minor findings were remediated through 41 append-only assaymech new-history EDIT transactions and verified by an independent read-only re-reviewer; zero duplicates exist across all 197 records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries

- retain: AssayMech:agar-dilution-mic-assay, AssayMech:antifungal-broth-microdilution-mic-assay, AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay, AssayMech:d-zone-inducible-clindamycin-resistance-assay, AssayMech:carba-np-colorimetric-carbapenemase-assay, AssayMech:biofilm-persister-biphasic-time-kill-assay. Operationally distinct antimicrobial susceptibility, diagnostic-resistance, and persister assays beyond existing Kirby-Bauer, bacterial broth microdilution, planktonic time-kill, and mCIM/eCIM records: solid antibiotic-incorporated agar dilution, CLSI M27-A4 yeast RPMI-1640 microdilution, CLSI 30 ug cefoxitin MRSA mecA screen, erythromycin-clindamycin D-zone inducible iMLSB detection, rapid acidimetric Carba NP hydrolysis, and biofilm-disrupted biphasic persister survival.
- retain: AssayMech:slide-coagulase-clumping-factor-assay, AssayMech:phage-spot-host-range-eop-assay, AssayMech:mitomycin-c-prophage-induction-plaque-assay, AssayMech:phage-transduction-frequency-cfu-pfu-assay. Non-overlapping diagnostic and phage-biology workflows: cell-surface bound clumping factor (10 s rabbit plasma slide) versus existing secreted free tube coagulase; host-range spot panel + reference-normalized EOP, SOS mitomycin-C lysogenic prophage induction, and phage-mediated chromosomal/plasmid transduction frequency (CFU/PFU) versus existing baseline double-agar plaque titration.
- retain: AssayMech:bioelectrochemical-chronoamperometry-eet-assay, AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay, AssayMech:anammox-15n-isotope-pairing-gc-irms-assay, AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay, AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay, AssayMech:syntrophic-propionate-methanogenesis-coculture-assay, AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay, AssayMech:sole-sulfur-source-minimal-growth-assay. Distinct biogeochemical, bioelectrochemical, syntrophic, and phototrophic metabolic assays expanding pinned METPO coverage across Electron transfer (1000805), Acetogenesis (1000845), Fermentation (1002005), Syntrophy (1002006), uses as sulfur source (2000020), uses for aerobic growth (2000043), and uses for anaerobic growth with light (2000051).
- retain: AssayMech:dual-boncat-click-translational-activity-assay, AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay, AssayMech:pma-viability-qpcr-ddpcr-assay, AssayMech:clsm-live-dead-biofilm-3d-architecture-assay, AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay, AssayMech:hoechst-33342-polyphosphate-fluorometric-assay, AssayMech:nile-red-pha-granule-fluorescence-assay, AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay, AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay. Distinct single-cell physiological, viability, polymer-accumulation, and chemotaxonomic characterization methods (bio-orthogonal click translation, HCR-FISH 16S rRNA fluorescence enumeration, PMA viability qPCR/ddPCR, 3D CLSM Comstat2 biofilm architecture, XTT-menadione formazan reduction, Hoechst 33342 fluorometric polyphosphate, Nile red PHA screening, 6 M HCl peptidoglycan diamino-acid TLC, and 2D polar lipid TLC).
- retain: AssayMech:galleria-mellonella-larvae-virulence-survival-assay, AssayMech:epithelial-cell-adhesion-cfu-assay, AssayMech:cobalt60-gamma-radiation-cfu-survival-assay, AssayMech:ames-salmonella-reverse-mutation-assay, AssayMech:luria-delbruck-fluctuation-mutation-rate-assay, AssayMech:pairwise-relative-fitness-competition-assay. Distinct host-interaction, radiobiology, mutagenesis, and evolutionary fitness assays (invertebrate Galleria survival grounded strictly to parent class METPO:1004000 pathogenic to host while keeping 1004002-1004004 CONTEXT_ONLY, mammalian epithelial CFU adhesion, Cobalt-60 ionizing gamma D10 survival, Ames Salmonella reverse mutagenicity, Luria-Delbruck fluctuation mutation rate, and Malthusian pairwise relative fitness competition).

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| src-abouelfetouh-2019-pmc6868752 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6868752/; PMCID PMC6868752; DOI 10.1186/s13756-019-0611-6; projection curation/sources/abouelfetouh-2019-pmc6868752.json | supports | Independently audited raw PMC JATS XML (PMC6868752, 151688 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/abouelfetouh-2019-pmc6868752.json. |
| src-an-2026-pmc13729200 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13729200/; PMCID PMC13729200; DOI 10.1128/spectrum.01825-26; projection curation/sources/an-2026-pmc13729200.json | supports | Independently audited raw PMC JATS XML (PMC13729200, 127622 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/an-2026-pmc13729200.json. |
| src-avila-cabre-2023-pmc10655335 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10655335/; PMCID PMC10655335; DOI 10.1186/s12934-023-02241-9; projection curation/sources/avila-cabre-2023-pmc10655335.json | supports | Independently audited raw PMC JATS XML (PMC10655335, 191660 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/avila-cabre-2023-pmc10655335.json. |
| src-azzam-2023-pmc10920565 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10920565/; PMCID PMC10920565; DOI 10.1007/s42770-023-01177-x; projection curation/sources/azzam-2023-pmc10920565.json | supports | Independently audited raw PMC JATS XML (PMC10920565, 99757 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/azzam-2023-pmc10920565.json. |
| src-baran-2023-pmc10916352 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10916352/; PMCID PMC10916352; DOI 10.1177/10915818231215692; projection curation/sources/baran-2023-pmc10916352.json | supports | Independently audited raw PMC JATS XML (PMC10916352, 132304 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/baran-2023-pmc10916352.json. |
| src-bowring-2022-pmc8826898 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8826898/; PMCID PMC8826898; DOI 10.1128/spectrum.02423-21; projection curation/sources/bowring-2022-pmc8826898.json | supports | Independently audited raw PMC JATS XML (PMC8826898, 104981 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/bowring-2022-pmc8826898.json. |
| src-cherbuin-2025-pmc12929009 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12929009/; PMCID PMC12929009; DOI 10.1177/26416549251386042; projection curation/sources/cherbuin-2025-pmc12929009.json | supports | Independently audited raw PMC JATS XML (PMC12929009, 143282 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/cherbuin-2025-pmc12929009.json. |
| src-dallastella-2026-pmc13645139 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13645139/; PMCID PMC13645139; DOI 10.1099/jmm.0.002205; projection curation/sources/dallastella-2026-pmc13645139.json | supports | Independently audited raw PMC JATS XML (PMC13645139, 99786 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/dallastella-2026-pmc13645139.json. |
| src-doloman-2024-pmc10787695 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10787695/; PMCID PMC10787695; DOI 10.1007/s00253-023-12955-w; projection curation/sources/doloman-2024-pmc10787695.json | supports | Independently audited raw PMC JATS XML (PMC10787695, 167693 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/doloman-2024-pmc10787695.json. |
| src-fabisch-2013-pmc3866512 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3866512/; PMCID PMC3866512; DOI 10.3389/fmicb.2013.00390; projection curation/sources/fabisch-2013-pmc3866512.json | supports | Independently audited raw PMC JATS XML (PMC3866512, 174554 bytes, license CC-BY-3.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/fabisch-2013-pmc3866512.json. |
| src-fones-2026-pmc13343836 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13343836/; PMCID PMC13343836; DOI 10.1128/mbio.01079-26; projection curation/sources/fones-2026-pmc13343836.json | supports | Independently audited raw PMC JATS XML (PMC13343836, 101251 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/fones-2026-pmc13343836.json. |
| src-g-c-2026-pmc13492134 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13492134/; PMCID PMC13492134; DOI 10.1128/jb.00223-26; projection curation/sources/g-c-2026-pmc13492134.json | supports | Independently audited raw PMC JATS XML (PMC13492134, 183792 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/g-c-2026-pmc13492134.json. |
| src-gindt-2024-pmc11405475 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11405475/; PMCID PMC11405475; DOI 10.1007/s00253-024-13303-2; projection curation/sources/gindt-2024-pmc11405475.json | supports | Independently audited raw PMC JATS XML (PMC11405475, 162612 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/gindt-2024-pmc11405475.json. |
| src-hennessa-2025-pmc12507995 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12507995/; PMCID PMC12507995; DOI 10.1007/s00253-025-13597-w; projection curation/sources/hennessa-2025-pmc12507995.json | supports | Independently audited raw PMC JATS XML (PMC12507995, 148807 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/hennessa-2025-pmc12507995.json. |
| src-hughes-2025-pmc12186936 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12186936/; PMCID PMC12186936; DOI 10.1371/journal.pone.0327115; projection curation/sources/hughes-2025-pmc12186936.json | supports | Independently audited raw PMC JATS XML (PMC12186936, 116409 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/hughes-2025-pmc12186936.json. |
| src-ji-2026-pmc13119494 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13119494/; PMCID PMC13119494; DOI 10.3390/microorganisms14040758; projection curation/sources/ji-2026-pmc13119494.json | supports | Independently audited raw PMC JATS XML (PMC13119494, 141683 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/ji-2026-pmc13119494.json. |
| src-jia-2021-pmc10077247 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10077247/; PMCID PMC10077247; DOI 10.1007/s42995-021-00098-8; projection curation/sources/jia-2021-pmc10077247.json | supports | Independently audited raw PMC JATS XML (PMC10077247, 122760 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/jia-2021-pmc10077247.json. |
| src-kalvelage-2011-pmc3247244 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3247244/; PMCID PMC3247244; DOI 10.1371/journal.pone.0029299; projection curation/sources/kalvelage-2011-pmc3247244.json | supports | Independently audited raw PMC JATS XML (PMC3247244, 182020 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/kalvelage-2011-pmc3247244.json. |
| src-katayama-2026-pmc13077300 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13077300/; PMCID PMC13077300; DOI 10.1093/ismejo/wrag059; projection curation/sources/katayama-2026-pmc13077300.json | supports | Independently audited raw PMC JATS XML (PMC13077300, 150674 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/katayama-2026-pmc13077300.json. |
| src-khan-2026-pmc13340146 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13340146/; PMCID PMC13340146; DOI 10.1128/spectrum.00248-26; projection curation/sources/khan-2026-pmc13340146.json | supports | Independently audited raw PMC JATS XML (PMC13340146, 189132 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/khan-2026-pmc13340146.json. |
| src-khatun-2023-pmc10536470 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10536470/; PMCID PMC10536470; DOI 10.1093/jimb/kuad028; projection curation/sources/khatun-2023-pmc10536470.json | supports | Independently audited raw PMC JATS XML (PMC10536470, 114566 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/khatun-2023-pmc10536470.json. |
| src-kummel-2016-pmc5061776 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5061776/; PMCID PMC5061776; DOI 10.3389/fmicb.2016.01603; projection curation/sources/kummel-2016-pmc5061776.json | supports | Independently audited raw PMC JATS XML (PMC5061776, 131603 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/kummel-2016-pmc5061776.json. |
| src-ley-2023-pmc10269927 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10269927/; PMCID PMC10269927; DOI 10.1128/spectrum.04424-22; projection curation/sources/ley-2023-pmc10269927.json | supports | Independently audited raw PMC JATS XML (PMC10269927, 152526 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/ley-2023-pmc10269927.json. |
| src-lutz-2026-pmc13436325 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13436325/; PMCID PMC13436325; DOI 10.1128/spectrum.00969-26; projection curation/sources/lutz-2026-pmc13436325.json | supports | Independently audited raw PMC JATS XML (PMC13436325, 125795 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/lutz-2026-pmc13436325.json. |
| src-mahmoud-2024-pmc11302069 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11302069/; PMCID PMC11302069; DOI 10.1128/spectrum.00422-24; projection curation/sources/mahmoud-2024-pmc11302069.json | supports | Independently audited raw PMC JATS XML (PMC11302069, 238330 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/mahmoud-2024-pmc11302069.json. |
| src-mankel-2026-pmc13188899 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13188899/; PMCID PMC13188899; DOI 10.1128/aem.02391-25; projection curation/sources/mankel-2026-pmc13188899.json | supports | Independently audited raw PMC JATS XML (PMC13188899, 176917 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/mankel-2026-pmc13188899.json. |
| src-mann-2026-pmc13825964 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13825964/; PMCID PMC13825964; DOI 10.1128/aac.00698-26; projection curation/sources/mann-2026-pmc13825964.json | supports | Independently audited raw PMC JATS XML (PMC13825964, 246556 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/mann-2026-pmc13825964.json. |
| src-miller-2026-pmc13786953 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13786953/; PMCID PMC13786953; DOI 10.1021/acsomega.6c08389; projection curation/sources/miller-2026-pmc13786953.json | supports | Independently audited raw PMC JATS XML (PMC13786953, 98718 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/miller-2026-pmc13786953.json. |
| src-munir-2026-pmc12852162 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12852162/; PMCID PMC12852162; DOI 10.1007/s00253-026-13714-3; projection curation/sources/munir-2026-pmc12852162.json | supports | Independently audited raw PMC JATS XML (PMC12852162, 144607 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/munir-2026-pmc12852162.json. |
| src-pan-2026-pmc13712858 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13712858/; PMCID PMC13712858; DOI 10.1128/aac.00650-26; projection curation/sources/pan-2026-pmc13712858.json | supports | Independently audited raw PMC JATS XML (PMC13712858, 98480 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/pan-2026-pmc13712858.json. |
| src-pipes-2025-pmc12085384 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12085384/; PMCID PMC12085384; DOI 10.1007/s00203-025-04354-8; projection curation/sources/pipes-2025-pmc12085384.json | supports | Independently audited raw PMC JATS XML (PMC12085384, 209875 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/pipes-2025-pmc12085384.json. |
| src-radchenkova-2020-pmc7762148 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7762148/; PMCID PMC7762148; DOI 10.3390/microorganisms8121935; projection curation/sources/radchenkova-2020-pmc7762148.json | supports | Independently audited raw PMC JATS XML (PMC7762148, 82987 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/radchenkova-2020-pmc7762148.json. |
| src-ram-talib-2019-pmc6556361 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6556361/; PMCID PMC6556361; DOI 10.1155/2019/5785387; projection curation/sources/ram-talib-2019-pmc6556361.json | supports | Independently audited raw PMC JATS XML (PMC6556361, 127864 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/ram-talib-2019-pmc6556361.json. |
| src-salpadoru-2025-pmc12632274 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12632274/; PMCID PMC12632274; DOI 10.1128/jb.00189-25; projection curation/sources/salpadoru-2025-pmc12632274.json | supports | Independently audited raw PMC JATS XML (PMC12632274, 390079 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/salpadoru-2025-pmc12632274.json. |
| src-sobol-2026-pmc13436075 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13436075/; PMCID PMC13436075; DOI 10.1128/spectrum.00286-26; projection curation/sources/sobol-2026-pmc13436075.json | supports | Independently audited raw PMC JATS XML (PMC13436075, 165149 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/sobol-2026-pmc13436075.json. |
| src-souza-2026-pmc13687208 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13687208/; PMCID PMC13687208; DOI 10.1007/s00284-026-05197-2; projection curation/sources/souza-2026-pmc13687208.json | supports | Independently audited raw PMC JATS XML (PMC13687208, 139012 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/souza-2026-pmc13687208.json. |
| src-stulanovic-2025-pmc12542781 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12542781/; PMCID PMC12542781; DOI 10.1128/aem.00863-25; projection curation/sources/stulanovic-2025-pmc12542781.json | supports | Independently audited raw PMC JATS XML (PMC12542781, 207816 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/stulanovic-2025-pmc12542781.json. |
| src-tenkanen-2026-pmc13020758 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13020758/; PMCID PMC13020758; DOI 10.1371/journal.pcbi.1014087; projection curation/sources/tenkanen-2026-pmc13020758.json | supports | Independently audited raw PMC JATS XML (PMC13020758, 183331 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/tenkanen-2026-pmc13020758.json. |
| src-timsina-2020-pmc7787115 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7787115/; PMCID PMC7787115; DOI 10.2144/fsoa-2020-0092; projection curation/sources/timsina-2020-pmc7787115.json | supports | Independently audited raw PMC JATS XML (PMC7787115, 80391 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/timsina-2020-pmc7787115.json. |
| src-wang-2022-pmc9788042 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9788042/; PMCID PMC9788042; DOI 10.3390/microorganisms10122515; projection curation/sources/wang-2022-pmc9788042.json | supports | Independently audited raw PMC JATS XML (PMC9788042, 118208 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/wang-2022-pmc9788042.json. |
| src-wirachman-2024-pmc11658703 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11658703/; PMCID PMC11658703; DOI 10.1371/journal.pgen.1011417; projection curation/sources/wirachman-2024-pmc11658703.json | supports | Independently audited raw PMC JATS XML (PMC11658703, 250326 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/wirachman-2024-pmc11658703.json. |
| src-won-2025-pmc12688033 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12688033/; PMCID PMC12688033; DOI 10.1099/ijsem.0.006996; projection curation/sources/won-2025-pmc12688033.json | supports | Independently audited raw PMC JATS XML (PMC12688033, 93989 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/won-2025-pmc12688033.json. |
| src-xu-2024-pmc11708043 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11708043/; PMCID PMC11708043; DOI 10.1128/mbio.02675-24; projection curation/sources/xu-2024-pmc11708043.json | supports | Independently audited raw PMC JATS XML (PMC11708043, 147585 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/xu-2024-pmc11708043.json. |
| src-yan-2021-pmc8353737 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8353737/; PMCID PMC8353737; DOI 10.1186/s12896-021-00708-4; projection curation/sources/yan-2021-pmc8353737.json | supports | Independently audited raw PMC JATS XML (PMC8353737, 87247 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/yan-2021-pmc8353737.json. |
| src-yan-2022-pmc9047365 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9047365/; PMCID PMC9047365; DOI 10.1186/s12934-022-01794-5; projection curation/sources/yan-2022-pmc9047365.json | supports | Independently audited raw PMC JATS XML (PMC9047365, 101735 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/yan-2022-pmc9047365.json. |
| src-yang-2023-pmc10288211 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10288211/; PMCID PMC10288211; DOI 10.3389/fmicb.2023.1149981; projection curation/sources/yang-2023-pmc10288211.json | supports | Independently audited raw PMC JATS XML (PMC10288211, 111025 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/yang-2023-pmc10288211.json. |
| src-yang-2025-pmc12269051 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12269051/; PMCID PMC12269051; DOI 10.1080/20002297.2025.2533174; projection curation/sources/yang-2025-pmc12269051.json | supports | Independently audited raw PMC JATS XML (PMC12269051, 97649 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/yang-2025-pmc12269051.json. |
| src-yousfi-2026-pmc13352529 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13352529/; PMCID PMC13352529; DOI 10.1093/ismejo/wrag149; projection curation/sources/yousfi-2026-pmc13352529.json | supports | Independently audited raw PMC JATS XML (PMC13352529, 177972 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/yousfi-2026-pmc13352529.json. |
| src-zhuo-2019-pmc7033078 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7033078/; PMCID PMC7033078; DOI 10.1007/s10482-019-01347-8; projection curation/sources/zhuo-2019-pmc7033078.json | supports | Independently audited raw PMC JATS XML (PMC7033078, 114591 bytes, license CC-BY-4.0) against cited xml:#&lt;id&gt; sections, tables, permissions, and projection curation/sources/zhuo-2019-pmc7033078.json. |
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
| metpo-METPO-1000805 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1225 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000805 (Electron transfer, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000806 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1226 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000806 (Disproportionation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000844 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1264 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000844 (Methanogenesis, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000845 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1265 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000845 (Acetogenesis, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000870 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1290 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000870 (sporulation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000871 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1291 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000871 (spore forming, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000872 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1292 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000872 (non-spore forming, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1000881 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1293 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000881 (cell length, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1000882 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1294 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000882 (cell width, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1002005 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1337 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1002005 (Fermentation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1002006 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1338 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1002006 (Syntrophy, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1003000 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1373 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1003000 (pH growth preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1003021 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1383 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1003021 (pigmentation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1004000 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1394 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1004000 (pathogenic to host, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED). |
| metpo-METPO-1004002 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1395 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1004002 (animal pathogen, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1004003 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1396 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1004003 (plant pathogen, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
| metpo-METPO-1004004 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1397 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1004004 (human pathogen, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY). |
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
| metpo-METPO-2000020 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1475 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000020 (uses as sulfur source, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000043 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1498 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000043 (uses for aerobic growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000049 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1504 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000049 (uses for anaerobic growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000051 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1506 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000051 (uses for anaerobic growth with light, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000064 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1513 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000064 (tolerates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000065 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1514 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000065 (does not tolerate, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000200 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1520 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000200 (disproportionates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000202 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1522 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000202 (produces, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000210 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1530 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000210 (accumulates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000302 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1561 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000302 (shows activity of, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000517 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1579 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000517 (grows in, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| metpo-METPO-2000601 | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1581 | supports | Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000601 (denitrifies, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED). |
| native-gate-c6a4d40 | just check; ruff + assaymech validate + assaymech.seed_audit + pytest -q | supports | Full native gate passed at commit c6a4d40 (exit 0): ruff passed, assaymech validate passed 197 records, seed_audit returned records=197, metpo_role_rows=104, sources=171, cmm_links=4, and pytest passed 300 tests (3 skipped). |
| vendored-and-template-gates-c6a4d40 | just check-vendored; just check-template; scripts/.vendored_canon_ref; workflow/mech-template.json | supports | All 22 governed artifacts matched the pinned claw revision (exit 0), and template/workflow profile checks returned status=current and Workflow profile valid (exit 0). |
| site-build-check-c6a4d40 | just build-site; just check-site; build/site/ | supports | Static catalogue built cleanly from commit c6a4d40 and passed check-site (197 records, 198 pages, valid bound hashes and local links). |
| rights-and-history-audit-c6a4d40 | LICENSE-DATA; curation/source-catalogue.json; history/records/; README.md; docs/seed-provenance.md; 49 Wave 3 XML sources (48 CC-BY-4.0, 1 CC-BY-3.0); 93 Wave 3 history sidecars; 197 total records | supports | All 49 raw Wave 3 XML &lt;permissions&gt; blocks matched recorded SPDX licenses (48 CC-BY-4.0, 1 CC-BY-3.0 on PMC3866512), all 171 catalogue projection_sha256 digests matched on-disk projections with zero stale/orphan facts, all 41 remediated records retained append-only CREATE+EDIT sidecars (38 CREATE+EDIT, 3 CREATE+EDIT+EDIT after re-review polish; 8 untouched clean records retained CREATE; 93/93 sidecars verified), all 148 prior records and prior review bundles remained untouched, and README.md and docs/seed-provenance.md match exact corpus counts. |
| wave3-remediation-rereview | Independent adversarial review (3 batch reviewers) + independent remediation re-reviewer; 49 Wave 3 assay records; 0 Blockers; 19 Major fixes; 66 Minor checks; 0 duplicates across 197 records | supports | Independent re-reviewer verified 0 Blockers, 20/20 Major fixes (19 initial + 1 cross-cutting MAJ-B1, plus 2 re-review-caught measurement.evidence follow-ups and 1 cosmetic deduplication), 66/66 Minor checks, 0/171 projection SHA mismatches, 0/104 METPO symmetry mismatches, 0/93 Wave 3 history sidecar mismatches, 0 remaining sub-field locator omissions across all 49 Wave 3 records, and final PASS verdict with 0 residual defects. |

## Limits And Additional Notes

- Full coverage applies to the 153 explicitly declared targets (49 Wave 3 microbiology operational assays + 104 METPO inventory rows) at commit c6a4d40, bringing the complete reviewed corpus to 197 records (188 microbiology operational assays, 6 METPO assay concepts, 3 CMM operational assays).
- Operational assay records capture specific primary-study methods and stated limitations rather than universal inter-laboratory standardization, detection limits, or organism-level phenotypes.
- External supplementary files and cited secondary guidelines (e.g., CLSI M02/M07/M27-A4/M57, OECD 471, Minnikin 1984, protocols.io DOIs) were not fetched beyond the 49 retained primary PMC JATS XML articles; deferred parameters remain explicit research_gaps.
- All 49 cited Wave 3 primary XML files are durably imported into the local private literature store (/Users/marcin/Literature via literature ingest --defer, exit 2) and retained in gitignored .temp/agy-20261210-microbio/wave3/selected_xml/, while Google Drive synchronization failed in the current session (literature sync exit 1; publication pending retry).
- Hosted GitHub CI and final merge authorization remain separate user-owned release gates; this review does not merge the branch.
- Three fresh-context independent adversarial reviewers audited the initial 49 Wave 3 records verbatim against raw PMC JATS XMLs, pinned METPO, and the full 197-record corpus, surfacing 0 Blockers, 19 Major findings, and 66 Minor findings (with zero duplicates across all 197 records).
- Remediation applied 41 append-only assaymech new-history --action EDIT transactions, updated 26 source projections and curation/source-catalogue.json SHA-256 digests, synced curation/metpo-role-inventory.json (removing methylotrophic-methanol-sole-carbon-growth-assay from METPO:2000043), and updated README.md and docs/seed-provenance.md.
- A fourth fresh-context independent read-only re-reviewer audited all 41 remediated records, caught 2 follow-up measurement.evidence omissions and 1 cosmetic duplication (fixed via 3 additional EDIT transactions -&gt; 93 Wave 3 sidecars total), and signed off PASS at commit c6a4d40 with 0/171 projection digest mismatches, 0/104 METPO symmetry mismatches, 0/93 sidecar mismatches, and 0 remaining defects.
- All three prior structured review bundles (initial seed, Wave 1, and Wave 2) remain byte-for-byte intact.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T170248Z-independent-microbio-wave3-cohort
kind: batch
repository: CultureBotAI/AssayMech
title: Independent adversarial scientific review of the 49-assay Wave 3 microbiology
  cohort and 104-row METPO inventory
started_at: '2026-12-10T16:05:00Z'
finished_at: '2026-12-10T17:02:48Z'
reviewer:
  identity: Independent four-agent read-only adversarial review and re-review panel
    (Gemini 4 Neon)
  kind: agent
  model: Gemini 4 Neon
  independence: independent
  independence_basis: Three isolated fresh-context read-only subagent reviewers audited
    all 49 newly curated Wave 3 microbiology operational assay records verbatim against
    raw PMC JATS XMLs, pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f,
    source projections, and corpus-wide 197-record boundaries (identifying 0 Blockers,
    19 Major findings, and 66 Minor findings). After the coordinator applied 41 append-only
    assaymech new-history EDIT transactions and updated README.md and docs/seed-provenance.md,
    a fourth isolated fresh-context read-only re-reviewer independently audited all
    41 remediated records (flagging 2 follow-up measurement.evidence omissions and
    1 cosmetic phrase duplication, all fixed via 3 follow-up EDIT transactions), then
    re-verified 171 source projections, 104 METPO rows, 93 Wave 3 history sidecars,
    and 0 remaining sub-field locator omissions across all 49 Wave 3 records and signed
    off PASS with 0 residual Blocker, Major, or Minor defects. None of the four reviewers
    authored or edited any repository file.
skill: .agents/skills/curate-assay/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: 'All 49 Wave 3 operational microbiology characterization assays (backed by
  49 unique primary CC-BY PMC JATS XML articles: 48 CC-BY-4.0 and 1 CC-BY-3.0) and
  all 104 rows of curation/metpo-role-inventory.json were independently audited against
  raw XMLs and pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f. All 19
  Major findings (sub-field evidence locator bindings, cross-section bleeds, S0003/Sec13/s4-10
  section retentions, 1% Tween20 stock dilution correction, METPO:2000043 removal
  from methylotrophic-methanol-sole-carbon-growth-assay, undefined +/- dispersion
  metric disclosures, and chromate Table 3 count correction) and actionable Minor
  findings were remediated via 41 append-only assaymech new-history EDIT transactions
  and verified resolved by an independent read-only re-reviewer at commit c6a4d40
  (0 Blockers, 0 residual Majors, 197/197 valid records, 300 passing tests, 198 static
  site pages, zero duplicates across 197 records, and all 22 governed artifacts unchanged).'
source:
  git_revision: c6a4d406fe4ac00dc1594d67ef355471a8baafee
  state: git_commit
  inputs:
  - path: LICENSE-DATA
    sha256: 517b6605bce0788f48cb8d2254da11f60fdcef63dd00b02f0dca97115e69115e
    role: context
  - path: README.md
    sha256: 1cdfe62e082dbc1d152318230ca69473896c7779ee8a2b0463d1f95780be0295
    role: context
  - path: curation/metpo-role-inventory.json
    sha256: e58726c9bb442c0250cdc8dca4c8dada1df122f958950127dcabcd9a1253d216
    role: target
  - path: curation/seed-selection.json
    sha256: 4d106afb63fea63a50a8411d4e2eb733f544f382fd2738bf5f1d3040637450df
    role: context
  - path: curation/source-catalogue.json
    sha256: 7762c030b468ef08d7fde814b6421188514b01915523076fb62225a634734632
    role: context
  - path: curation/sources/abouelfetouh-2019-pmc6868752.json
    sha256: 1ef534c538c7cd12b0007231cdfb94dabb4b7c3516bb2223b56ddd78d2fa8ab1
    role: context
  - path: curation/sources/an-2026-pmc13729200.json
    sha256: 7b5a57933e75dea6e68181ff2d09ca98bcc2acb744904eb1b05592aa71d5a0f1
    role: context
  - path: curation/sources/avila-cabre-2023-pmc10655335.json
    sha256: 560ff7407b596022c995a3cb19e0535a396e98bdb9df0a0ae01009018d793411
    role: context
  - path: curation/sources/azzam-2023-pmc10920565.json
    sha256: b50fd8a308dd3eb24b7487bc21c0100dfda5429e694e4b49a0b66cac20a8bf73
    role: context
  - path: curation/sources/baran-2023-pmc10916352.json
    sha256: 86a797d2826fcaedef8ff743254e658b2c5abd74d5614e66d4bb108d7eb25182
    role: context
  - path: curation/sources/bowring-2022-pmc8826898.json
    sha256: 37914b105a8e8738606977f89e76c69c567d26f031bd9ed47454c8a50fedffc5
    role: context
  - path: curation/sources/cherbuin-2025-pmc12929009.json
    sha256: 8fbce0dbda2d7e50978ed545575d21c57b6c2733ffa51d68b71b2966fbf4cffa
    role: context
  - path: curation/sources/dallastella-2026-pmc13645139.json
    sha256: ec62bbb2cec597b1451604355250173c5be8fa25222a4c0bcbc965269df89161
    role: context
  - path: curation/sources/doloman-2024-pmc10787695.json
    sha256: e865797af1f531d7ec049177bbe288e214e2dc457a2965bc3d619ace76704622
    role: context
  - path: curation/sources/fabisch-2013-pmc3866512.json
    sha256: 3bb098659ca5c0f3f568989a8df6777a8cc2941b7753b8b9d5e363d5a22496f0
    role: context
  - path: curation/sources/fones-2026-pmc13343836.json
    sha256: 1f18506d462fced79199c7d09647b452f9b2ee60928c3fed88067f1cd0fa9bc8
    role: context
  - path: curation/sources/g-c-2026-pmc13492134.json
    sha256: fdc80964edf1c66f1c9315d410d08390a88d816fb680301c185010fe86f59a67
    role: context
  - path: curation/sources/gindt-2024-pmc11405475.json
    sha256: 13b2b48a5696147d02927632a33e31965ce48619f1744890bddec52a9506f869
    role: context
  - path: curation/sources/hennessa-2025-pmc12507995.json
    sha256: d591bdbea29f6492adf7d380219da6f1933e068af429b5af47d3fd4b14bc9dac
    role: context
  - path: curation/sources/hughes-2025-pmc12186936.json
    sha256: 858bc3f6375fbc618fe1972a85e2940e04fabc9b9b9cf9867f9ecbd494ef795a
    role: context
  - path: curation/sources/ji-2026-pmc13119494.json
    sha256: 52f6ee7c5071629d872aba26d14baa33d5b9ee3d05fa68068c0c9d414f18dfda
    role: context
  - path: curation/sources/jia-2021-pmc10077247.json
    sha256: d4308641acd75bc9c7eb00bdecf347e2b2bdb9c663d5b59af3663f4f0b5003c5
    role: context
  - path: curation/sources/kalvelage-2011-pmc3247244.json
    sha256: 0861a23be84249ecca4ca13e0b20d135d0dac548e3419f5d56fe3207e54cda3c
    role: context
  - path: curation/sources/katayama-2026-pmc13077300.json
    sha256: 9b4ae9c8f7afc0ce659b86f89bf80f0ba628d3211e20913bd1bd04d729adc053
    role: context
  - path: curation/sources/khan-2026-pmc13340146.json
    sha256: b660503987eeb32c79d57720fe3b7970c61429f2480e86ff72c156156791fc9d
    role: context
  - path: curation/sources/khatun-2023-pmc10536470.json
    sha256: 28f6722c4e80ad867503016421a9b94cea4cf3e289c16a4694a6a903886cb26e
    role: context
  - path: curation/sources/kummel-2016-pmc5061776.json
    sha256: 0da5cd49875cd2a5c30a3e9bf9d31afcd1821b256067d0700368b5a279635cc0
    role: context
  - path: curation/sources/ley-2023-pmc10269927.json
    sha256: f0abc26ac67eece764118963b22ab8c7aad4b42d5a01ca8c5d1d3c3553f59044
    role: context
  - path: curation/sources/lutz-2026-pmc13436325.json
    sha256: 177729e695f0a5221d66de5f511b21309bb6a7267510ff75e55895103b90057b
    role: context
  - path: curation/sources/mahmoud-2024-pmc11302069.json
    sha256: 1848cb705ff4524d11da95de78945323f01776c478b2d802984ae918eec0a94d
    role: context
  - path: curation/sources/mankel-2026-pmc13188899.json
    sha256: 30657d1d9aebbc29c3cc685ff1f9587683ba9d62296710bd450792a7df183d41
    role: context
  - path: curation/sources/mann-2026-pmc13825964.json
    sha256: 588ddfb7a811102b9f6531ce40e02f86650d78d33e581817697a298ae85c9634
    role: context
  - path: curation/sources/metpo.json
    sha256: f51841ec90f163a1635fc4042a149d9ea025cf1a9bf817de2f4d273dd43205e5
    role: context
  - path: curation/sources/miller-2026-pmc13786953.json
    sha256: 903e382c7b64c719cbdaa51f76aa3da69c841cba11fc1a858ae8bdcd0d4e3ba7
    role: context
  - path: curation/sources/munir-2026-pmc12852162.json
    sha256: a0bddab4bbf9e3bbcc845fba334573279ed847b2f698daabc3c491e06ef024c3
    role: context
  - path: curation/sources/pan-2026-pmc13712858.json
    sha256: 7d6eb36739f91da0a6a7d602bed550ae15ee58fb3599ef4ff147c388d18940f7
    role: context
  - path: curation/sources/pipes-2025-pmc12085384.json
    sha256: 9fdb06682b1bdb657c5cb9abb8ae9b9a2d14b58e277616aae746bf0b440727f4
    role: context
  - path: curation/sources/radchenkova-2020-pmc7762148.json
    sha256: 9ed0aff3a53905fc3d7131767d9dd68c7edc9f68623eabb700be1984b399b8cc
    role: context
  - path: curation/sources/ram-talib-2019-pmc6556361.json
    sha256: ea72d348b0d594bc976ee5e52b42c01dad76d1caaaec508b962f9aeeee2343be
    role: context
  - path: curation/sources/salpadoru-2025-pmc12632274.json
    sha256: 5be6a06b6f8cce0fe78b775f19d4c3cfa71efaa8b7c0c3e36438d20e2e1184f7
    role: context
  - path: curation/sources/sobol-2026-pmc13436075.json
    sha256: 7f62c0cf3e99fce20f640eb85d68e164c7d39426a715cc34652c98a4c43c0b3f
    role: context
  - path: curation/sources/souza-2026-pmc13687208.json
    sha256: a4de80752c88bfac81b9b8f61f2fe6f325253031e7ec958089c8e31aad4b896e
    role: context
  - path: curation/sources/stulanovic-2025-pmc12542781.json
    sha256: 9098780b637ff6eed736250d895292e18ee353a399da388a38db117dae4a5e62
    role: context
  - path: curation/sources/tenkanen-2026-pmc13020758.json
    sha256: 5b99e500123a0303fcd74e18eedcd37553752fdd83543eb63d745ea4c5870d22
    role: context
  - path: curation/sources/timsina-2020-pmc7787115.json
    sha256: 42f0f714d87a9d70ca63792cbe2e37630611acef4b169d1abf2f97f70359cf11
    role: context
  - path: curation/sources/wang-2022-pmc9788042.json
    sha256: 16b761bef71be6ed73dfbdbeb1d8356d1876e347a19bf3069122e1963d93a3d2
    role: context
  - path: curation/sources/wirachman-2024-pmc11658703.json
    sha256: 3e1810c360f1117fb67f0c09eed3eb8034089e123762f015e27d36a59f8b4174
    role: context
  - path: curation/sources/won-2025-pmc12688033.json
    sha256: dd0a13e9dfe53172a95428c5fcee9549442e2473ccc279c09d31ef2cdd0314eb
    role: context
  - path: curation/sources/xu-2024-pmc11708043.json
    sha256: 6cb7d045ee494a0f7cfb2e8a7b2e78fd0443d6b18d4d1271a7778995d22e17b5
    role: context
  - path: curation/sources/yan-2021-pmc8353737.json
    sha256: cfc3bea84f1714682c2102cd5b9c0a6c6bee782981c54c212dce41794d82fad3
    role: context
  - path: curation/sources/yan-2022-pmc9047365.json
    sha256: 959dd28336df433aabcf4429a439b3514f1713b324373fe35d3e16af8cec28f7
    role: context
  - path: curation/sources/yang-2023-pmc10288211.json
    sha256: 1da4eef1911b759f97c93cb4f3643a5ba3c671bda5271c3ec624fe4456bc60be
    role: context
  - path: curation/sources/yang-2025-pmc12269051.json
    sha256: 194dc5d8382f8642664f927ace6fa216e5dff881f4d8408918b1c77fb508e5c1
    role: context
  - path: curation/sources/yousfi-2026-pmc13352529.json
    sha256: 0ce97a84ab666d3bc307271a438ad37c245037a0d0a7f984c1714230e1adaa91
    role: context
  - path: curation/sources/zhuo-2019-pmc7033078.json
    sha256: 66d5f0e16fecaed0474fce4d950695af3eee1247d2616dd82c3c0df01a99403c
    role: context
  - path: data/assays/agar-dilution-mic-assay.yaml
    sha256: f7313100d00b9040e069592a069458b60f9374dbbadb84254af2d6c6fc69ab01
    role: target
  - path: data/assays/ames-salmonella-reverse-mutation-assay.yaml
    sha256: bb07fab8ce885304247f3e76ff42ac594a6681798f60d93acdbc37ab244dd517
    role: target
  - path: data/assays/anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay.yaml
    sha256: ee7515c59329396110bf0835b9d49dc6b99457e055680528c822c76003675eea
    role: target
  - path: data/assays/anammox-15n-isotope-pairing-gc-irms-assay.yaml
    sha256: 25b30d4666f14785f6b1d0b5bb7804254aaa24726a6a12ce4d1ac46fd6346873
    role: target
  - path: data/assays/antifungal-broth-microdilution-mic-assay.yaml
    sha256: b3dd3fa29c08dfd3f07683a62c81ca8be39768b5280e771cfbe3f09016839c6d
    role: target
  - path: data/assays/aspergillus-cell-free-4-mug-beta-glucuronidase-assay.yaml
    sha256: 02759509aa74b91ab242a9786c2902a578420181fb506de0b593d8c6e466ba1a
    role: target
  - path: data/assays/bioelectrochemical-chronoamperometry-eet-assay.yaml
    sha256: 60c309276feff67e565b65364f64cea970d5441b229c3e50db07e709d7966801
    role: target
  - path: data/assays/biofilm-persister-biphasic-time-kill-assay.yaml
    sha256: fcc7c4fc49359ce8fc3f297eaca002d1175914b1f1b304859bfbc6a9dd2da186
    role: target
  - path: data/assays/calcofluor-white-fungal-cell-wall-stain-assay.yaml
    sha256: 461fa1ef89170292d89fece355e57e9454477c71c7161b42a0b48abe99df1157
    role: target
  - path: data/assays/carba-np-colorimetric-carbapenemase-assay.yaml
    sha256: bf8bf21543e6010d3af9896133d7f4fe4f8f55aeb8b15b3a4ff1302f4ebd53ae
    role: target
  - path: data/assays/cefoxitin-disk-diffusion-mrsa-screen-assay.yaml
    sha256: d8354be6c628953d068f7f4723f0697d7143996f58cb6972de1a4c511fa1c64f
    role: target
  - path: data/assays/chemostat-steady-state-exopolymer-yield-assay.yaml
    sha256: e2fe9a2330761709126186284156297e1d5c0f118e82cf442b810ea8b2d9ca8f
    role: target
  - path: data/assays/chromate-reduction-diphenylcarbazide-assay.yaml
    sha256: ac894764295f9140db80db3e19a48861d98b0852fea4ba2268575f51ebd64c0c
    role: target
  - path: data/assays/clsm-live-dead-biofilm-3d-architecture-assay.yaml
    sha256: dffcaf7442ee361e41c26a0958a1e5d365afa8c5e9af7fcdccfa2d7dadc56b78
    role: target
  - path: data/assays/coaggregation-spectrophotometric-assay.yaml
    sha256: b33fadace9ed073788e02c38fcf524b1e3bb6af12798576faf402f4c3c7b9dc5
    role: target
  - path: data/assays/cobalt60-gamma-radiation-cfu-survival-assay.yaml
    sha256: 7c019f79eaf4b4490ed71460f7aaddb240ae9b11aadddef3535ac740b97de9a5
    role: target
  - path: data/assays/d-zone-inducible-clindamycin-resistance-assay.yaml
    sha256: c5f015949425d3e3d5c9c80d1cd50b000d2b03b737fb413905ca7854ca0a51e9
    role: target
  - path: data/assays/dual-boncat-click-translational-activity-assay.yaml
    sha256: f01cb1aa174a67ba2fe4570ba6b77e941a269ee7b0b1c64f63caf7f7a05478d1
    role: target
  - path: data/assays/dual-culture-antifungal-antagonism-plate-assay.yaml
    sha256: 8aa2a69f823cae66e88eb38d369fe6eb4dd653c0c7cc788ecbd2f8255cba7366
    role: target
  - path: data/assays/elastin-congo-red-elastase-assay.yaml
    sha256: 3dd318e7bb3a4e18df5ffd23c4e707e9582fb7e01f9b752096ff77401f0e7d90
    role: target
  - path: data/assays/epithelial-cell-adhesion-cfu-assay.yaml
    sha256: 1c9c769ff191b689ead14a881e2c0c8c1782ac015acdc18b8e46602a2c6739d2
    role: target
  - path: data/assays/fibrin-plate-fibrinolytic-assay.yaml
    sha256: 1df79bdf3de8d37474680fbcaafff55f60b2cdb611722c79f996dd39695fb507
    role: target
  - path: data/assays/galleria-mellonella-larvae-virulence-survival-assay.yaml
    sha256: 7037a25bc1c43f5ebfd070db939d59ad6988436541d7572f8a81dea349c3f274
    role: target
  - path: data/assays/h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay.yaml
    sha256: e8c6076314084427e577c98ba1cd7fb96267f75951be3eecddbaf610f95ad704
    role: target
  - path: data/assays/hcr-fish-epifluorescence-cell-enumeration-assay.yaml
    sha256: ff1f797af911acdb1d1b0456133fb1fe5c5894012e540f594df33801b3c4e862
    role: target
  - path: data/assays/hoechst-33342-polyphosphate-fluorometric-assay.yaml
    sha256: 37df863bebf29cef569460dbe7683b5866d0f70a409fb905f8a4a77db39efcd9
    role: target
  - path: data/assays/luria-delbruck-fluctuation-mutation-rate-assay.yaml
    sha256: 7eae5fa4268e1c5c46d1ac8e4f957d0cd32dfe55ee79b346c7a1cf92b64cbeb1
    role: target
  - path: data/assays/manganese-lignin-peroxidase-spectrophotometric-assay.yaml
    sha256: 97b9d67d365daee49622e47038631034f134e556eaaf022ff30d6e0886a0e867
    role: target
  - path: data/assays/manganese-oxidation-leucoberbelin-blue-assay.yaml
    sha256: e0392738cb2aa39bd287be6e451e2e6a3cfd2bc083930bb41b29266f028f4f3f
    role: target
  - path: data/assays/methylotrophic-methanol-sole-carbon-growth-assay.yaml
    sha256: ca7bbe9dbb331f6e9389d545a560bd0c27562cabc98f95b431bd32c2ea7731c0
    role: target
  - path: data/assays/microaerobic-iron-oxidation-gradient-tube-assay.yaml
    sha256: 8a93e39e6a1522884f1230785b9f8e65b43a41fce2151adc98f2e52d820fb5ba
    role: target
  - path: data/assays/mitomycin-c-prophage-induction-plaque-assay.yaml
    sha256: 581023c3ae3feae8ddb23568642e3776303c0dbafb3d2a4ec31238df2890e90c
    role: target
  - path: data/assays/nile-red-pha-granule-fluorescence-assay.yaml
    sha256: 9f676aefd965a7ce9a6c993b5d8ec3521bbb1e5b5f81b9a4c28f216572e7dd84
    role: target
  - path: data/assays/pairwise-relative-fitness-competition-assay.yaml
    sha256: 0c7f3f623754daae678f9a9adb2025f53e844ea0a40155dadffd363d3ed1f3b1
    role: target
  - path: data/assays/peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay.yaml
    sha256: 47189cfe49eacc2ecaca7f1955207665f21f0767e508f0e84fb3d6f264b6d329
    role: target
  - path: data/assays/phage-spot-host-range-eop-assay.yaml
    sha256: 3f6f1668a367a4735ce7a39c4f8255a0e60158edd337873e3f95b9aea39bb2cb
    role: target
  - path: data/assays/phage-transduction-frequency-cfu-pfu-assay.yaml
    sha256: 6825650bcc9d399c80784ad4865cf74cff6d9a77fec9622119c45d15c4fd77b4
    role: target
  - path: data/assays/phototrophic-anaerobic-light-aerobic-dark-growth-assay.yaml
    sha256: 28e690ac3440acf416dd9058d9a5107edfa330dec3aa23f1e011a880458737d2
    role: target
  - path: data/assays/pma-viability-qpcr-ddpcr-assay.yaml
    sha256: 60f44abf8ee42455f9f31dc775de94b669d292a8e9a1498e87f1b6707a496b74
    role: target
  - path: data/assays/polar-lipid-2d-tlc-chemotaxonomy-assay.yaml
    sha256: 1b4c7f970ce32df2491ce0f453d55e0f5c2fcb4c9d8cc07aebd0bb9c659033b8
    role: target
  - path: data/assays/scfa-organic-acid-fermentation-hplc-rid-assay.yaml
    sha256: 1da8e05b8d61e691f8e4897b225edcdf5017df7d50405edb8c0e25aa6e96ab98
    role: target
  - path: data/assays/slide-coagulase-clumping-factor-assay.yaml
    sha256: d549f3e1deae8343c340949f448bbfa80cdcfe29bb1cce41ebfe072b68038a01
    role: target
  - path: data/assays/sole-sulfur-source-minimal-growth-assay.yaml
    sha256: 46a7ed7e6d2ebcde19cb927923fd6ec6b30bd2428314b5791a2cde1c5e5b1012
    role: target
  - path: data/assays/split-plate-volatile-antagonism-assay.yaml
    sha256: 127af45e35834f566820a612b25c0642887f335398f42fb3dae35bd2d5fb0c22
    role: target
  - path: data/assays/syntrophic-propionate-methanogenesis-coculture-assay.yaml
    sha256: c2fd93ba6193f7e80ad117ba9246b8f51df75fe775db2b408c260ebd5a5fe62b
    role: target
  - path: data/assays/vibrio-fischeri-lux-bioluminescence-luminometry-assay.yaml
    sha256: 6bb41d391903dfae0d00f81ced96e3728fe79a8622e5e76a907471789d31a9e9
    role: target
  - path: data/assays/vibrio-harveyi-bb170-ai2-bioluminescence-bioassay.yaml
    sha256: 2595259b8ea368fa515af9efff290720186e7c5541c821264f133fa65c2f7350
    role: target
  - path: data/assays/xtt-menadione-tetrazolium-metabolic-activity-assay.yaml
    sha256: c014f6972fee7a63d279169a37f9c136347e23efd4de81bc78e8949cd48275b7
    role: target
  - path: data/assays/zinc-oxide-agar-solubilization-plate-assay.yaml
    sha256: 2a3f94d53420cf3aa3c3da6660e5511eb83739932fde3e3515816cca1e0abffe
    role: target
  - path: docs/seed-provenance.md
    sha256: c0bc146a9200e42953890cdb805121f7d009219ff263aeb444953a8515d98deb
    role: context
  - path: history/records/agar-dilution-mic-assay/2026-12-10T155659Z-assay-microbio-curation-667e0c.yaml
    sha256: 59dfd2df4b7cef4400940aac50948988b8f041327bb5aa5972772e74366469d1
    role: context
  - path: history/records/agar-dilution-mic-assay/2026-12-10T163658Z-assay-microbio-curation-0b4fd9.yaml
    sha256: 794c1abdce56729fc7d9a5f769bf49f5abca5537be7c0a5d02b4ad1820b2e801
    role: context
  - path: history/records/ames-salmonella-reverse-mutation-assay/2026-12-10T155708Z-assay-microbio-curation-50abf9.yaml
    sha256: e8695f0000130d523516309a6c5b4295cb62a17f2179f56f78674902287cad26
    role: context
  - path: history/records/ames-salmonella-reverse-mutation-assay/2026-12-10T163706Z-assay-microbio-curation-9c24ce.yaml
    sha256: e7fca6221fa92c37190522d60bf2b363a122fb3df143bcbdb7beb1554878f074
    role: context
  - path: history/records/anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay/2026-12-10T155717Z-assay-microbio-curation-f148b0.yaml
    sha256: 561c82f5167f358a230744f04a7c25c53d14c474a8ca54954ddc74123d90dc74
    role: context
  - path: history/records/anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay/2026-12-10T163714Z-assay-microbio-curation-b4ebf1.yaml
    sha256: 3d25343272084edd500fb0a87f360b551aef2232f9a2ab5424eb530e94999733
    role: context
  - path: history/records/anammox-15n-isotope-pairing-gc-irms-assay/2026-12-10T155725Z-assay-microbio-curation-f3044e.yaml
    sha256: 73d018b3cde8f959b1a7cca14ad8a0cc7bdd24bc20d298ec4c52cc1f059ccda9
    role: context
  - path: history/records/anammox-15n-isotope-pairing-gc-irms-assay/2026-12-10T163725Z-assay-microbio-curation-4936aa.yaml
    sha256: 6b4d92da813352828c81e702ea9ff9ead36294c97c136d788d49151766625c11
    role: context
  - path: history/records/antifungal-broth-microdilution-mic-assay/2026-12-10T155734Z-assay-microbio-curation-fdbfdb.yaml
    sha256: cd449e01954bc72625e7d06c5348ca5b5d5111558d47bd43ffbb2c7759106dd8
    role: context
  - path: history/records/antifungal-broth-microdilution-mic-assay/2026-12-10T163733Z-assay-microbio-curation-09cb05.yaml
    sha256: efe09325fe69fe8d6b543414153d1cfd5701548f68d674edeea376e602a669f0
    role: context
  - path: history/records/aspergillus-cell-free-4-mug-beta-glucuronidase-assay/2026-12-10T155744Z-assay-microbio-curation-f49b27.yaml
    sha256: 676ffcb4eaaf2e90cba90d8f456bac00aa6a0149e1670690d30c882db915062f
    role: context
  - path: history/records/aspergillus-cell-free-4-mug-beta-glucuronidase-assay/2026-12-10T163740Z-assay-microbio-curation-1e5ce3.yaml
    sha256: 2b24c73f9645a6af97e5ee0b752d169207d1489f98172e4089b208d57f91a847
    role: context
  - path: history/records/bioelectrochemical-chronoamperometry-eet-assay/2026-12-10T155753Z-assay-microbio-curation-4481b5.yaml
    sha256: 1137ea2424425aae4d6f60743f8b8e318c0a74e51203237192fc784259567dcf
    role: context
  - path: history/records/bioelectrochemical-chronoamperometry-eet-assay/2026-12-10T163746Z-assay-microbio-curation-7dc8d3.yaml
    sha256: 2f34d771dbe48ecd6a510dd325a6ba0d6ffb3e653344f96f05fb5eb6a55ccaa4
    role: context
  - path: history/records/biofilm-persister-biphasic-time-kill-assay/2026-12-10T155802Z-assay-microbio-curation-c76364.yaml
    sha256: 87e3f091a38cc3256056698a80f4c002846ba4ef836b8b6ce3b70551d7cb6e3b
    role: context
  - path: history/records/biofilm-persister-biphasic-time-kill-assay/2026-12-10T163753Z-assay-microbio-curation-aab9fc.yaml
    sha256: 0dab87784d462a1c9634ae3a8e7103d28531adfb25acd7a50372a14ac7b3ef4c
    role: context
  - path: history/records/calcofluor-white-fungal-cell-wall-stain-assay/2026-12-10T155810Z-assay-microbio-curation-99d6eb.yaml
    sha256: d52d3c5dd6e6a8fc2fdd93885dc1354548b42e1a8a6657d3deb8ea7c305fce83
    role: context
  - path: history/records/calcofluor-white-fungal-cell-wall-stain-assay/2026-12-10T163800Z-assay-microbio-curation-bab906.yaml
    sha256: 17515569cd66e19f4a027eb1d29c94c662cefe1c9cade288faa0a54c128d217a
    role: context
  - path: history/records/carba-np-colorimetric-carbapenemase-assay/2026-12-10T155818Z-assay-microbio-curation-aab71d.yaml
    sha256: 02b96f213fd53063ae7adbd17084f91f876830716c786c6b018598d35c562499
    role: context
  - path: history/records/cefoxitin-disk-diffusion-mrsa-screen-assay/2026-12-10T155826Z-assay-microbio-curation-99c428.yaml
    sha256: e7becf6193af0eb5f220d25ca07a9034fcf20dec75016cbf7e2cc18a11fc1f06
    role: context
  - path: history/records/cefoxitin-disk-diffusion-mrsa-screen-assay/2026-12-10T163808Z-assay-microbio-curation-18816a.yaml
    sha256: d24cb94ef251ba78b9699ef898f01ff3a7ac2299012b00814d93dd27f71e7da2
    role: context
  - path: history/records/chemostat-steady-state-exopolymer-yield-assay/2026-12-10T155834Z-assay-microbio-curation-249cdc.yaml
    sha256: 804713ef1f33966bfc1af40c024484d59025fd29e508a4f6e6f32cc530b6c778
    role: context
  - path: history/records/chemostat-steady-state-exopolymer-yield-assay/2026-12-10T163815Z-assay-microbio-curation-df539f.yaml
    sha256: 2f878fbf2a637945bd427a594d3a0c8454cb322569a8db5c0c27333da0f4448b
    role: context
  - path: history/records/chromate-reduction-diphenylcarbazide-assay/2026-12-10T155844Z-assay-microbio-curation-1c3351.yaml
    sha256: 833f2c9081d4e36f81a7d88cc23a8b4cc1d2d85ebce02e1429200cbc7dd86384
    role: context
  - path: history/records/chromate-reduction-diphenylcarbazide-assay/2026-12-10T163822Z-assay-microbio-curation-f45498.yaml
    sha256: 86fd56f8baf54445b7effb03fd991a6b47459addfef4d68d4c7f4401ae73a0c3
    role: context
  - path: history/records/clsm-live-dead-biofilm-3d-architecture-assay/2026-12-10T155854Z-assay-microbio-curation-405584.yaml
    sha256: fa15dcef9aa481fb5874cdd5b36d2518c621d9ec514d5c71550600673e8a7949
    role: context
  - path: history/records/clsm-live-dead-biofilm-3d-architecture-assay/2026-12-10T163829Z-assay-microbio-curation-fc32b9.yaml
    sha256: 2079a913b35130d8caae71106be05a55e6a1738c7fa776a4611beddca9bdcb60
    role: context
  - path: history/records/coaggregation-spectrophotometric-assay/2026-12-10T155905Z-assay-microbio-curation-828471.yaml
    sha256: 13a12427d96a829b4af5840c6eb4072132d93616ec080304c7b22cf6e8b57ec1
    role: context
  - path: history/records/coaggregation-spectrophotometric-assay/2026-12-10T163837Z-assay-microbio-curation-da7d1f.yaml
    sha256: c4f61220ba25da4e79f2a3b55bc4008389d9a1efb3199040ebc815f25d144a67
    role: context
  - path: history/records/cobalt60-gamma-radiation-cfu-survival-assay/2026-12-10T155916Z-assay-microbio-curation-ca2f6c.yaml
    sha256: 423dfa27efac052921701daa8c9759d972714f16803b8340560e46fea1e5f5a7
    role: context
  - path: history/records/cobalt60-gamma-radiation-cfu-survival-assay/2026-12-10T163843Z-assay-microbio-curation-cf4ce9.yaml
    sha256: 59e5a5a1f5064f44fd7254b685b8ea873b34a71a402b485c6fa4d0c0571f49a2
    role: context
  - path: history/records/d-zone-inducible-clindamycin-resistance-assay/2026-12-10T155926Z-assay-microbio-curation-26c21a.yaml
    sha256: bdd00547953d79ef265b89044b83ed6de6deb3a2d2639e79f0863e81e934009d
    role: context
  - path: history/records/d-zone-inducible-clindamycin-resistance-assay/2026-12-10T163850Z-assay-microbio-curation-e0788c.yaml
    sha256: bfe30e97ff6063a62356a7e97223e5c8a065c350fbd4f652d53f7b0355b908b2
    role: context
  - path: history/records/dual-boncat-click-translational-activity-assay/2026-12-10T155936Z-assay-microbio-curation-0484a4.yaml
    sha256: 02cc482e33f1e55dd682ef6005e64485ac79a6964a243744c57adbf2b7d29510
    role: context
  - path: history/records/dual-boncat-click-translational-activity-assay/2026-12-10T163857Z-assay-microbio-curation-10d66f.yaml
    sha256: bcf281264175e8870f724d18e8746ad637bf9a10968aebf270641bdbe1185eb1
    role: context
  - path: history/records/dual-boncat-click-translational-activity-assay/2026-12-10T165453Z-assay-microbio-curation-8cf62e.yaml
    sha256: 812abc0e77d3d25c9ae78717290b50cb0b856dc7ace1d0e04e853584bee1e02c
    role: context
  - path: history/records/dual-culture-antifungal-antagonism-plate-assay/2026-12-10T155946Z-assay-microbio-curation-5dc1fb.yaml
    sha256: 8294744ba659e9721de53a03a8975f037aabc643d4ee64a2861945e77b076570
    role: context
  - path: history/records/dual-culture-antifungal-antagonism-plate-assay/2026-12-10T163904Z-assay-microbio-curation-b85e15.yaml
    sha256: 7bb2b5cd5e6b6ef31ffeba715aeb88c034080aed29af3fe8178d8e0785f13bf1
    role: context
  - path: history/records/elastin-congo-red-elastase-assay/2026-12-10T155955Z-assay-microbio-curation-a9e69a.yaml
    sha256: ed8cad816001c5aa7b2148cd5cc7ace06427bd5853989686ff48a01e4e8ee5e4
    role: context
  - path: history/records/elastin-congo-red-elastase-assay/2026-12-10T163912Z-assay-microbio-curation-658d77.yaml
    sha256: 0c825ba2043d214dfb837f885bda2ee19178feca1bedd0fc0a178d81b3566a12
    role: context
  - path: history/records/epithelial-cell-adhesion-cfu-assay/2026-12-10T160004Z-assay-microbio-curation-4f6c92.yaml
    sha256: b5ad49d01e50b9d50a9812e97b973b7044aaff7b8a6cb8a83a156fe059fc8685
    role: context
  - path: history/records/epithelial-cell-adhesion-cfu-assay/2026-12-10T163919Z-assay-microbio-curation-984171.yaml
    sha256: 4955b3c7f0d7de292645ace1cba8ded555f8511353b8b6be0f128aa7a42482e8
    role: context
  - path: history/records/fibrin-plate-fibrinolytic-assay/2026-12-10T160013Z-assay-microbio-curation-37382b.yaml
    sha256: f7faefb9b9c7a282753e10f6a724a79c5f4bd481b1256caf04be582e56891730
    role: context
  - path: history/records/fibrin-plate-fibrinolytic-assay/2026-12-10T163926Z-assay-microbio-curation-e8c864.yaml
    sha256: 51a1f6f9dd89aa235270fa8c8ef8d0097e4c101d7df75c78e181bb1f78f43794
    role: context
  - path: history/records/galleria-mellonella-larvae-virulence-survival-assay/2026-12-10T160022Z-assay-microbio-curation-47b076.yaml
    sha256: 11ca943a10c98af7335e01b07766bff663cec1eab9c7b1c793d6189943656c29
    role: context
  - path: history/records/h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay/2026-12-10T160032Z-assay-microbio-curation-75ff6c.yaml
    sha256: 34b943607035e38885ae437e153b4df004514df7828f357cced8d3fc2d8a0660
    role: context
  - path: history/records/h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay/2026-12-10T163933Z-assay-microbio-curation-96edd2.yaml
    sha256: 5d0c2a2e191c37bd3ec0f543621a81ca9f7ded6faf96e4c586067168d098b8eb
    role: context
  - path: history/records/hcr-fish-epifluorescence-cell-enumeration-assay/2026-12-10T160039Z-assay-microbio-curation-06c417.yaml
    sha256: bafdf6ff1d9527a735cb1d8cbf15a8a8ca19b91f6ff47f0dde7890caeeb6fada
    role: context
  - path: history/records/hcr-fish-epifluorescence-cell-enumeration-assay/2026-12-10T163941Z-assay-microbio-curation-da4f45.yaml
    sha256: 4a7e5350e2907fa5a16ce10261af194e2082c9b280dfb497cfd715ff855bee12
    role: context
  - path: history/records/hcr-fish-epifluorescence-cell-enumeration-assay/2026-12-10T165500Z-assay-microbio-curation-164e69.yaml
    sha256: 5591e23ddaa2054081f763ada5f47000536ec6f04986bc8b46a25fefbaa812b2
    role: context
  - path: history/records/hoechst-33342-polyphosphate-fluorometric-assay/2026-12-10T160047Z-assay-microbio-curation-b404f6.yaml
    sha256: 2f0d07eb3da3f1bbf5e5e04f76b40a73da2d876ab98be82e0472190e19a1af09
    role: context
  - path: history/records/hoechst-33342-polyphosphate-fluorometric-assay/2026-12-10T163949Z-assay-microbio-curation-37c33d.yaml
    sha256: a8e85a38c2c375cb650d6d91b5a880ea60e8eafdd533d10272e67c6f777c8077
    role: context
  - path: history/records/luria-delbruck-fluctuation-mutation-rate-assay/2026-12-10T160057Z-assay-microbio-curation-ab96d6.yaml
    sha256: 13e57bbdb8fd825cc9eed907cd3bc60c863decf95b261c83fed7a27d3357546a
    role: context
  - path: history/records/manganese-lignin-peroxidase-spectrophotometric-assay/2026-12-10T160105Z-assay-microbio-curation-ed38f8.yaml
    sha256: 6513a2fb6a194b9acf4488bd3162a44f2a8496b90a41e5d2b797ff54e1976ccb
    role: context
  - path: history/records/manganese-lignin-peroxidase-spectrophotometric-assay/2026-12-10T163956Z-assay-microbio-curation-4cd441.yaml
    sha256: bcf21d707a4e48f7161f02db55a1feb19a8de126732cd4d09c7a0a5503d7da71
    role: context
  - path: history/records/manganese-oxidation-leucoberbelin-blue-assay/2026-12-10T160114Z-assay-microbio-curation-7c8d5c.yaml
    sha256: 31c9d2813f600462765e60ab2191a62db382dc5395f361d41b40868e5daa4f3c
    role: context
  - path: history/records/manganese-oxidation-leucoberbelin-blue-assay/2026-12-10T164008Z-assay-microbio-curation-db4f7e.yaml
    sha256: 8c666be5c70733c238317688af1e43d9a5542ce0b750a26befd1e0736e780650
    role: context
  - path: history/records/methylotrophic-methanol-sole-carbon-growth-assay/2026-12-10T160123Z-assay-microbio-curation-cac2ec.yaml
    sha256: ad919181cb4b4251cb39924a43a8e2694eb6db6be96e20f95ca44b7e4dc14852
    role: context
  - path: history/records/methylotrophic-methanol-sole-carbon-growth-assay/2026-12-10T164015Z-assay-microbio-curation-a82178.yaml
    sha256: 05048202e817c0ff1401adabdd8a41c02ef742f7e806a10b43d1d98fda2559d3
    role: context
  - path: history/records/microaerobic-iron-oxidation-gradient-tube-assay/2026-12-10T160133Z-assay-microbio-curation-ee75de.yaml
    sha256: 3590e17a9d114057f41ffd958e12d91aee38730146619a35ddebdd45200097e0
    role: context
  - path: history/records/microaerobic-iron-oxidation-gradient-tube-assay/2026-12-10T164021Z-assay-microbio-curation-24fa4e.yaml
    sha256: 67b90dc4aee4a51f43dbdf78b59385d064648601a6d0d3d2d4331c84746dc047
    role: context
  - path: history/records/mitomycin-c-prophage-induction-plaque-assay/2026-12-10T160142Z-assay-microbio-curation-d5e16b.yaml
    sha256: f1f661cc45695e4e44dcde9f5313a2f9236a28843a2badbbc7014c1fb38bb30f
    role: context
  - path: history/records/nile-red-pha-granule-fluorescence-assay/2026-12-10T160151Z-assay-microbio-curation-674e0d.yaml
    sha256: 9f4f0224d4069eafc64b33b0057267411d1e054d0fe984b7cfbc4a0f82d17b68
    role: context
  - path: history/records/nile-red-pha-granule-fluorescence-assay/2026-12-10T164028Z-assay-microbio-curation-825798.yaml
    sha256: 23d699a0ad11b81f67712fb22716fa71d794e32db4021b48902cf9941baa2907
    role: context
  - path: history/records/pairwise-relative-fitness-competition-assay/2026-12-10T160201Z-assay-microbio-curation-8a1344.yaml
    sha256: 866c003bf00c8c60bb726dbc2a020f1674300fbf8daae8e8f3812a21277afad7
    role: context
  - path: history/records/peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay/2026-12-10T160210Z-assay-microbio-curation-0ab970.yaml
    sha256: 05f0cd7dc2647f4c559b8c77af3dfc9846dc4d0302d37b3c3d9db7054b8f6248
    role: context
  - path: history/records/phage-spot-host-range-eop-assay/2026-12-10T160220Z-assay-microbio-curation-fef849.yaml
    sha256: 995c05eef8df72231662f506f966aab883fc2d2734b59528d63bde9f15aa2fdb
    role: context
  - path: history/records/phage-spot-host-range-eop-assay/2026-12-10T164034Z-assay-microbio-curation-6ff0fa.yaml
    sha256: d13542e6562b24e7dd199028487937dff207c887ef2228a4966b3a90890bcc5a
    role: context
  - path: history/records/phage-transduction-frequency-cfu-pfu-assay/2026-12-10T160228Z-assay-microbio-curation-c3cd76.yaml
    sha256: 5a54469e229b98b85ef61d1a4dab1f0294a85bd5f1356d12325c26088df0f938
    role: context
  - path: history/records/phage-transduction-frequency-cfu-pfu-assay/2026-12-10T164041Z-assay-microbio-curation-30f6c4.yaml
    sha256: 582083552c3a5dbdd44fd02b75a7d063d50b831a30ae4e0ed100c33a1ade0f0b
    role: context
  - path: history/records/phototrophic-anaerobic-light-aerobic-dark-growth-assay/2026-12-10T160236Z-assay-microbio-curation-59fcd1.yaml
    sha256: fa8d683183eb48f7ac8295d50f497b4f030e5e01598ab3079f836617f65caede
    role: context
  - path: history/records/phototrophic-anaerobic-light-aerobic-dark-growth-assay/2026-12-10T164047Z-assay-microbio-curation-6257b6.yaml
    sha256: 5939be94218b780fc714e87a000a178c444022439e140e583bcf38561095bd00
    role: context
  - path: history/records/pma-viability-qpcr-ddpcr-assay/2026-12-10T160244Z-assay-microbio-curation-461ac3.yaml
    sha256: 30228915b606422b569a613733167b0880b44e09435915c63fdf26f670e5d432
    role: context
  - path: history/records/pma-viability-qpcr-ddpcr-assay/2026-12-10T164054Z-assay-microbio-curation-323fd8.yaml
    sha256: a278fa9d32f291da1d1e4fd45ba143d02da58c208cfc1a8781d65549b5f8dcf2
    role: context
  - path: history/records/polar-lipid-2d-tlc-chemotaxonomy-assay/2026-12-10T160253Z-assay-microbio-curation-702f4f.yaml
    sha256: 47ddd7499720c6af6dfb1303dedf58499b231a495bc64f5328cc2c27d9350e8c
    role: context
  - path: history/records/scfa-organic-acid-fermentation-hplc-rid-assay/2026-12-10T160303Z-assay-microbio-curation-75af97.yaml
    sha256: 9d54f29bdb215502e69727d78a3190dee3d146c1712a913e9d467e89b52b8b55
    role: context
  - path: history/records/scfa-organic-acid-fermentation-hplc-rid-assay/2026-12-10T164100Z-assay-microbio-curation-cae699.yaml
    sha256: 859598d898c16df08f9a8eb7c6b2f4979bbeea3a361f8fbd2869dad33c54d6af
    role: context
  - path: history/records/slide-coagulase-clumping-factor-assay/2026-12-10T160312Z-assay-microbio-curation-cd506c.yaml
    sha256: 355d4e4f45d1657937920d7a1981445b8a870d657330bb7c0ca46298d2d2293c
    role: context
  - path: history/records/sole-sulfur-source-minimal-growth-assay/2026-12-10T160320Z-assay-microbio-curation-60366f.yaml
    sha256: 770d7e6db7488ae285e61623bd39e48955120d77ea9a8d3bb76599abdc7d493c
    role: context
  - path: history/records/sole-sulfur-source-minimal-growth-assay/2026-12-10T164108Z-assay-microbio-curation-e9ac03.yaml
    sha256: cf3a09de44e5600ed810b21e18bca3cd0d5b6b5bc150c49efa1b675efd2d3e5a
    role: context
  - path: history/records/split-plate-volatile-antagonism-assay/2026-12-10T160328Z-assay-microbio-curation-d346d1.yaml
    sha256: 652ecbcd05cf57223bd8e5b895f000f83e990b7bc70a2b850f296d0776433086
    role: context
  - path: history/records/split-plate-volatile-antagonism-assay/2026-12-10T164114Z-assay-microbio-curation-464e10.yaml
    sha256: 6a61c88c7901ecaab1d975e743e90609428208b5fcd4fb5c3d4646796eca604d
    role: context
  - path: history/records/syntrophic-propionate-methanogenesis-coculture-assay/2026-12-10T160335Z-assay-microbio-curation-a6bfab.yaml
    sha256: 5358fe170119fb5943a1566e335c89b8045fa9a21b92ca50a43785a3b3847b68
    role: context
  - path: history/records/syntrophic-propionate-methanogenesis-coculture-assay/2026-12-10T164121Z-assay-microbio-curation-dc6b3f.yaml
    sha256: 3e0135d70b605788f995a48c59a136dae66102465b85704d21c367128fe0a1cf
    role: context
  - path: history/records/syntrophic-propionate-methanogenesis-coculture-assay/2026-12-10T165508Z-assay-microbio-curation-2f3685.yaml
    sha256: 76ad078342882b0b70f6f4640eaddbefff663554cf3afcceedddd817cde5c8b4
    role: context
  - path: history/records/vibrio-fischeri-lux-bioluminescence-luminometry-assay/2026-12-10T160343Z-assay-microbio-curation-d4545c.yaml
    sha256: 33d06d0f309bfeb89255388d741b15959b158a1617ac9ca4537863b331dc1e9c
    role: context
  - path: history/records/vibrio-fischeri-lux-bioluminescence-luminometry-assay/2026-12-10T164127Z-assay-microbio-curation-8db90a.yaml
    sha256: 9fa975ac916470f60774b4360f841e96d1b93b7fc8be38ab69ea1a8234610575
    role: context
  - path: history/records/vibrio-harveyi-bb170-ai2-bioluminescence-bioassay/2026-12-10T160351Z-assay-microbio-curation-a7657f.yaml
    sha256: 153504f1298c44f428c0c2609b278b47fccc350a2dd11ad111ee9d7519af420d
    role: context
  - path: history/records/vibrio-harveyi-bb170-ai2-bioluminescence-bioassay/2026-12-10T164134Z-assay-microbio-curation-2af14e.yaml
    sha256: bb4e02d182544759d280b9811547ef4ec82c31d99bdcce8104f15b511a7a0641
    role: context
  - path: history/records/xtt-menadione-tetrazolium-metabolic-activity-assay/2026-12-10T160400Z-assay-microbio-curation-83dbfa.yaml
    sha256: 8b39f4b7a950cd8022f44465cf7397b87927ce3b9d514eee1c3e96c9f55b7772
    role: context
  - path: history/records/xtt-menadione-tetrazolium-metabolic-activity-assay/2026-12-10T164141Z-assay-microbio-curation-742367.yaml
    sha256: f4a0268643f1911b007b70a3dc90cc63ecb6ab148ee5affdcbcefb304f35aea7
    role: context
  - path: history/records/zinc-oxide-agar-solubilization-plate-assay/2026-12-10T160410Z-assay-microbio-curation-790d84.yaml
    sha256: 8aad8eeb45932f05532fc866f152ef877029507d259d6c263ea5fcdd140d8491
    role: context
  - path: history/records/zinc-oxide-agar-solubilization-plate-assay/2026-12-10T164149Z-assay-microbio-curation-94a4f8.yaml
    sha256: 8955bc0e4389a24f1c97788060f624728f945d512766c9c944932347831ea9e7
    role: context
  - path: src/assaymech/cli.py
    sha256: 4f7ce9ad2b92e6365c1e3f14c400d7674a077261cec806c958475a2c84f0723a
    role: context
  - path: src/assaymech/schema/assaymech.yaml
    sha256: 6c460886731a10e803c2143a04930d9c3791b722f083d243395a918dbf8f3d85
    role: context
  - path: src/assaymech/seed_audit.py
    sha256: 6c454f2b74302252d64405897d6d9a9be2d2cb6c69ef8ee78bdbcf74422decbf
    role: context
  - path: src/assaymech/validate.py
    sha256: 547afc5693ea2de8367d27ca18f84f6748272c12378d45d5f98c1881601f6944
    role: context
  - path: tests/test_seed_evidence.py
    sha256: 2a7a8dd46ee6d01892f7fe5e64e53fe567bc664444bb71c2f7b68122bb1874de
    role: context
scope:
  description: All 49 newly added Wave 3 operational microbiology characterization
    assay records plus all 104 rows of the final bounded METPO role inventory at commit
    c6a4d40, audited together with all 49 Wave 3 primary JATS XML sources, source
    projections, append-only history sidecars, updated documentation, and seed_audit.py
    / test_seed_evidence.py gates.
  selection: All 49 Wave 3 data/assays/*.yaml records added after commit 877cb7b plus
    /rows/0 through /rows/103 in curation/metpo-role-inventory.json at commit c6a4d40.
  coverage: full
  population_size: 153
  reviewed_target_ids:
  - AssayMech:agar-dilution-mic-assay
  - AssayMech:ames-salmonella-reverse-mutation-assay
  - AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:antifungal-broth-microdilution-mic-assay
  - AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay
  - AssayMech:bioelectrochemical-chronoamperometry-eet-assay
  - AssayMech:biofilm-persister-biphasic-time-kill-assay
  - AssayMech:calcofluor-white-fungal-cell-wall-stain-assay
  - AssayMech:carba-np-colorimetric-carbapenemase-assay
  - AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay
  - AssayMech:chemostat-steady-state-exopolymer-yield-assay
  - AssayMech:chromate-reduction-diphenylcarbazide-assay
  - AssayMech:clsm-live-dead-biofilm-3d-architecture-assay
  - AssayMech:coaggregation-spectrophotometric-assay
  - AssayMech:cobalt60-gamma-radiation-cfu-survival-assay
  - AssayMech:d-zone-inducible-clindamycin-resistance-assay
  - AssayMech:dual-boncat-click-translational-activity-assay
  - AssayMech:dual-culture-antifungal-antagonism-plate-assay
  - AssayMech:elastin-congo-red-elastase-assay
  - AssayMech:epithelial-cell-adhesion-cfu-assay
  - AssayMech:fibrin-plate-fibrinolytic-assay
  - AssayMech:galleria-mellonella-larvae-virulence-survival-assay
  - AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay
  - AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay
  - AssayMech:hoechst-33342-polyphosphate-fluorometric-assay
  - AssayMech:luria-delbruck-fluctuation-mutation-rate-assay
  - AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay
  - AssayMech:manganese-oxidation-leucoberbelin-blue-assay
  - AssayMech:methylotrophic-methanol-sole-carbon-growth-assay
  - AssayMech:microaerobic-iron-oxidation-gradient-tube-assay
  - AssayMech:mitomycin-c-prophage-induction-plaque-assay
  - AssayMech:nile-red-pha-granule-fluorescence-assay
  - AssayMech:pairwise-relative-fitness-competition-assay
  - AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay
  - AssayMech:phage-spot-host-range-eop-assay
  - AssayMech:phage-transduction-frequency-cfu-pfu-assay
  - AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay
  - AssayMech:pma-viability-qpcr-ddpcr-assay
  - AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay
  - AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay
  - AssayMech:slide-coagulase-clumping-factor-assay
  - AssayMech:sole-sulfur-source-minimal-growth-assay
  - AssayMech:split-plate-volatile-antagonism-assay
  - AssayMech:syntrophic-propionate-methanogenesis-coculture-assay
  - AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay
  - AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay
  - AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay
  - AssayMech:zinc-oxide-agar-solubilization-plate-assay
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
  - selection:METPO:1000805
  - selection:METPO:1000806
  - selection:METPO:1000844
  - selection:METPO:1000845
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1002005
  - selection:METPO:1002006
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1004000
  - selection:METPO:1004002
  - selection:METPO:1004003
  - selection:METPO:1004004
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
  - selection:METPO:2000020
  - selection:METPO:2000043
  - selection:METPO:2000049
  - selection:METPO:2000051
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000200
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  - selection:METPO:2000601
  exclusions:
  - target: Nine initial seed records, 78 Wave 1 microbiology assays, and 61 Wave
      2 microbiology assays
    reason: Previously reviewed in 20261109T025518Z-independent-initial-assay-seed,
      20261210T074202Z-independent-microbio-assay-cohort, and 20261210T143003Z-independent-microbio-wave2-cohort;
      verified unchanged and duplicate-free against Wave 3.
  - target: 19 exhausted classical microbiology candidate topics without qualifying
      OA JATS XML primary methods+readouts
    reason: Multi-sweep PMC/Europe PMC OA searches confirmed no qualifying peer-reviewed
      primary OA JATS XML articles with complete experimental method+readout for 19
      remaining niche classical topics (agarase Lugol plate, ammonification, bacitracin
      disk, capnophilic CO2, cornmeal Dalmau chlamydospore, fermentative H2 GC, gliding
      motility agar edge, Haemophilus X/V satellitism, hemocytometer direct count,
      Knallgas H2 oxidation, LIA, malonate, membrane filtration CFU, oligotrophic
      dilution, oxidative H2O2 survival, phenylalanine deaminase, Aleksandrov K-solubilization,
      PYR hydrolysis, tobacco HR).
targets:
- target_id: AssayMech:agar-dilution-mic-assay
  path: data/assays/agar-dilution-mic-assay.yaml
  label: CLSI agar dilution minimum inhibitory concentration (MIC) assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/agar-dilution-mic-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:ames-salmonella-reverse-mutation-assay
  path: data/assays/ames-salmonella-reverse-mutation-assay.yaml
  label: Ames Salmonella typhimurium histidine reverse mutation pre-incubation plate
    assay (OECD 471)
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/ames-salmonella-reverse-mutation-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay
  path: data/assays/anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay.yaml
  label: Anaerobic stationary-phase hydrogenogenic CO oxidation headspace GC-TCD assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  path: data/assays/anammox-15n-isotope-pairing-gc-irms-assay.yaml
  label: 15N isotope-pairing Exetainer GC/IRMS anaerobic ammonium oxidation (anammox)
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/anammox-15n-isotope-pairing-gc-irms-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:antifungal-broth-microdilution-mic-assay
  path: data/assays/antifungal-broth-microdilution-mic-assay.yaml
  label: Modified CLSI M27-A4 yeast-phase antifungal broth microdilution MIC assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/antifungal-broth-microdilution-mic-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay
  path: data/assays/aspergillus-cell-free-4-mug-beta-glucuronidase-assay.yaml
  label: Fungal cell-free extract 4-MUG fluorometric beta-glucuronidase (GUS) reporter
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/aspergillus-cell-free-4-mug-beta-glucuronidase-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:bioelectrochemical-chronoamperometry-eet-assay
  path: data/assays/bioelectrochemical-chronoamperometry-eet-assay.yaml
  label: Three-electrode bioelectrochemical chronoamperometry and turnover cyclic
    voltammetry extracellular electron transfer (EET) assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/bioelectrochemical-chronoamperometry-eet-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:biofilm-persister-biphasic-time-kill-assay
  path: data/assays/biofilm-persister-biphasic-time-kill-assay.yaml
  label: Biofilm-associated antibiotic persister biphasic time-kill CFU assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/biofilm-persister-biphasic-time-kill-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:calcofluor-white-fungal-cell-wall-stain-assay
  path: data/assays/calcofluor-white-fungal-cell-wall-stain-assay.yaml
  label: Calcofluor White fluorescence microscopy fungal cell wall integrity stain
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/calcofluor-white-fungal-cell-wall-stain-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:carba-np-colorimetric-carbapenemase-assay
  path: data/assays/carba-np-colorimetric-carbapenemase-assay.yaml
  label: CarbAcineto NP rapid colorimetric imipenem-hydrolysis carbapenemase assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/carba-np-colorimetric-carbapenemase-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay
  path: data/assays/cefoxitin-disk-diffusion-mrsa-screen-assay.yaml
  label: Cefoxitin 30 ug disc diffusion MRSA susceptibility screening assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/cefoxitin-disk-diffusion-mrsa-screen-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:chemostat-steady-state-exopolymer-yield-assay
  path: data/assays/chemostat-steady-state-exopolymer-yield-assay.yaml
  label: Stirred-tank chemostat steady-state biomass, substrate consumption, and exopolymer
    yield assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/chemostat-steady-state-exopolymer-yield-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:chromate-reduction-diphenylcarbazide-assay
  path: data/assays/chromate-reduction-diphenylcarbazide-assay.yaml
  label: 1,5-Diphenylcarbazide (DPC) colorimetric hexavalent chromium [Cr(VI)] reduction
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/chromate-reduction-diphenylcarbazide-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:clsm-live-dead-biofilm-3d-architecture-assay
  path: data/assays/clsm-live-dead-biofilm-3d-architecture-assay.yaml
  label: Confocal laser scanning microscopy (CLSM) SYTO 9/PI 3D biofilm architecture
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/clsm-live-dead-biofilm-3d-architecture-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:coaggregation-spectrophotometric-assay
  path: data/assays/coaggregation-spectrophotometric-assay.yaml
  label: Spectrophotometric bacterial co-aggregation sedimentation assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/coaggregation-spectrophotometric-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:cobalt60-gamma-radiation-cfu-survival-assay
  path: data/assays/cobalt60-gamma-radiation-cfu-survival-assay.yaml
  label: Cobalt-60 gamma ionizing radiation CFU survival and D10 assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/cobalt60-gamma-radiation-cfu-survival-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:d-zone-inducible-clindamycin-resistance-assay
  path: data/assays/d-zone-inducible-clindamycin-resistance-assay.yaml
  label: Erythromycin-clindamycin D-zone inducible clindamycin resistance disk diffusion
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/d-zone-inducible-clindamycin-resistance-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:dual-boncat-click-translational-activity-assay
  path: data/assays/dual-boncat-click-translational-activity-assay.yaml
  label: Bio-orthogonal non-canonical amino acid tagging (dual-BONCAT) click-chemistry
    translational activity assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/dual-boncat-click-translational-activity-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:dual-culture-antifungal-antagonism-plate-assay
  path: data/assays/dual-culture-antifungal-antagonism-plate-assay.yaml
  label: Four-point dual-culture plate confrontation antifungal antagonism assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/dual-culture-antifungal-antagonism-plate-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:elastin-congo-red-elastase-assay
  path: data/assays/elastin-congo-red-elastase-assay.yaml
  label: Elastin-Congo red (ECR) spectrophotometric elastase activity assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/elastin-congo-red-elastase-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:epithelial-cell-adhesion-cfu-assay
  path: data/assays/epithelial-cell-adhesion-cfu-assay.yaml
  label: Caco-2 intestinal epithelial cell bacterial adhesion Triton X-100 lysis CFU
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/epithelial-cell-adhesion-cfu-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:fibrin-plate-fibrinolytic-assay
  path: data/assays/fibrin-plate-fibrinolytic-assay.yaml
  label: Thrombin-clotted bovine fibrin-agarose plate fibrinolytic clearing assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/fibrin-plate-fibrinolytic-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:galleria-mellonella-larvae-virulence-survival-assay
  path: data/assays/galleria-mellonella-larvae-virulence-survival-assay.yaml
  label: Galleria mellonella larva hemocoel injection Kaplan-Meier virulence survival
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/galleria-mellonella-larvae-virulence-survival-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay
  path: data/assays/h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay.yaml
  label: Pressurized H2/CO2 and CO/CO2 anaerobic serum-bottle acetogenesis HPLC-RID
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay
  path: data/assays/hcr-fish-epifluorescence-cell-enumeration-assay.yaml
  label: Hybridization chain reaction fluorescence in situ hybridization (HCR-FISH)
    epifluorescence microbial detection and enumeration assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/hcr-fish-epifluorescence-cell-enumeration-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:hoechst-33342-polyphosphate-fluorometric-assay
  path: data/assays/hoechst-33342-polyphosphate-fluorometric-assay.yaml
  label: Hoechst 33342 (NucBlue) 96-well fluorometric intracellular polyphosphate
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/hoechst-33342-polyphosphate-fluorometric-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:luria-delbruck-fluctuation-mutation-rate-assay
  path: data/assays/luria-delbruck-fluctuation-mutation-rate-assay.yaml
  label: Luria-Delbrück fluctuation spontaneous mutation rate and mutant-screening
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/luria-delbruck-fluctuation-mutation-rate-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay
  path: data/assays/manganese-lignin-peroxidase-spectrophotometric-assay.yaml
  label: Crude-supernatant manganese peroxidase (2,6-DMP) and lignin peroxidase (veratryl
    alcohol) spectrophotometric assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/manganese-lignin-peroxidase-spectrophotometric-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:manganese-oxidation-leucoberbelin-blue-assay
  path: data/assays/manganese-oxidation-leucoberbelin-blue-assay.yaml
  label: Leucoberbelin blue (LBB) colorimetric Mn(II) oxidation assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/manganese-oxidation-leucoberbelin-blue-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:methylotrophic-methanol-sole-carbon-growth-assay
  path: data/assays/methylotrophic-methanol-sole-carbon-growth-assay.yaml
  label: Methylotrophic yeast buffered minimal methanol growth-kinetics and HPLC-RI
    substrate-consumption assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/methylotrophic-methanol-sole-carbon-growth-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:microaerobic-iron-oxidation-gradient-tube-assay
  path: data/assays/microaerobic-iron-oxidation-gradient-tube-assay.yaml
  label: FeS-plug semi-solid gradient-tube microaerobic Fe(II) oxidation MPN assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/microaerobic-iron-oxidation-gradient-tube-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:mitomycin-c-prophage-induction-plaque-assay
  path: data/assays/mitomycin-c-prophage-induction-plaque-assay.yaml
  label: Mitomycin C SOS prophage induction and double-layer indicator plaque assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/mitomycin-c-prophage-induction-plaque-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:nile-red-pha-granule-fluorescence-assay
  path: data/assays/nile-red-pha-granule-fluorescence-assay.yaml
  label: Nile red whole-cell microplate fluorometric polyhydroxyalkanoate (PHA) granule
    screening assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/nile-red-pha-granule-fluorescence-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:pairwise-relative-fitness-competition-assay
  path: data/assays/pairwise-relative-fitness-competition-assay.yaml
  label: Pairwise serial-transfer solid-agar competitive relative fitness (Malthusian-parameter)
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/pairwise-relative-fitness-competition-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay
  path: data/assays/peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay.yaml
  label: Cell-wall peptidoglycan acid-hydrolysis TLC diamino-acid chemotaxonomy assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:phage-spot-host-range-eop-assay
  path: data/assays/phage-spot-host-range-eop-assay.yaml
  label: Bacteriophage spot-on-the-lawn host-range and efficiency of plating (EOP)
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/phage-spot-host-range-eop-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:phage-transduction-frequency-cfu-pfu-assay
  path: data/assays/phage-transduction-frequency-cfu-pfu-assay.yaml
  label: Bacteriophage phi11 generalized and comparative transduction frequency assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/phage-transduction-frequency-cfu-pfu-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay
  path: data/assays/phototrophic-anaerobic-light-aerobic-dark-growth-assay.yaml
  label: Phototrophic anaerobic-light versus aerobic-dark growth and starvation-survival
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/phototrophic-anaerobic-light-aerobic-dark-growth-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:pma-viability-qpcr-ddpcr-assay
  path: data/assays/pma-viability-qpcr-ddpcr-assay.yaml
  label: Propidium monoazide (PMA) viability qPCR and triplex droplet digital PCR
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/pma-viability-qpcr-ddpcr-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay
  path: data/assays/polar-lipid-2d-tlc-chemotaxonomy-assay.yaml
  label: Two-dimensional thin-layer chromatography (2D-TLC) cellular polar lipid chemotaxonomy
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/polar-lipid-2d-tlc-chemotaxonomy-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay
  path: data/assays/scfa-organic-acid-fermentation-hplc-rid-assay.yaml
  label: Anaerobic fermentation short-chain fatty acid and organic acid HPLC-RID assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/scfa-organic-acid-fermentation-hplc-rid-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:slide-coagulase-clumping-factor-assay
  path: data/assays/slide-coagulase-clumping-factor-assay.yaml
  label: Slide coagulase (clumping factor / bound coagulase) rabbit-plasma agglutination
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/slide-coagulase-clumping-factor-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:sole-sulfur-source-minimal-growth-assay
  path: data/assays/sole-sulfur-source-minimal-growth-assay.yaml
  label: Sole-sulfur-source defined minimal-medium automated growth curve assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/sole-sulfur-source-minimal-growth-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:split-plate-volatile-antagonism-assay
  path: data/assays/split-plate-volatile-antagonism-assay.yaml
  label: Bicameral split-plate microbial volatile organic compound (VOC) antifungal
    antagonism assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/split-plate-volatile-antagonism-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:syntrophic-propionate-methanogenesis-coculture-assay
  path: data/assays/syntrophic-propionate-methanogenesis-coculture-assay.yaml
  label: Anaerobic syntrophic propionate-oxidizing methanogenic coculture HPLC/GC-TCD
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/syntrophic-propionate-methanogenesis-coculture-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay
  path: data/assays/vibrio-fischeri-lux-bioluminescence-luminometry-assay.yaml
  label: Vibrio fischeri lux-operon endogenous bioluminescence luminometry and microplate
    assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/vibrio-fischeri-lux-bioluminescence-luminometry-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay
  path: data/assays/vibrio-harveyi-bb170-ai2-bioluminescence-bioassay.yaml
  label: Vibrio harveyi BB170 autoinducer-2 (AI-2) cell-free supernatant bioluminescence
    bioassay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/vibrio-harveyi-bb170-ai2-bioluminescence-bioassay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay
  path: data/assays/xtt-menadione-tetrazolium-metabolic-activity-assay.yaml
  label: XTT-menadione 96-well tetrazolium formazan cellular metabolic-activity assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/xtt-menadione-tetrazolium-metabolic-activity-assay.yaml
    role: native operational assay record authored through assaymech new-history
- target_id: AssayMech:zinc-oxide-agar-solubilization-plate-assay
  path: data/assays/zinc-oxide-agar-solubilization-plate-assay.yaml
  label: Insoluble zinc oxide (ZnO) agar halo-clearance solubilization index assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/zinc-oxide-agar-solubilization-plate-assay.yaml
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
- target_id: selection:METPO:1000805
  path: curation/metpo-role-inventory.json
  selector: /rows/22
  label: Electron transfer
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000806
  path: curation/metpo-role-inventory.json
  selector: /rows/23
  label: Disproportionation
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000844
  path: curation/metpo-role-inventory.json
  selector: /rows/24
  label: Methanogenesis
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000845
  path: curation/metpo-role-inventory.json
  selector: /rows/25
  label: Acetogenesis
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000870
  path: curation/metpo-role-inventory.json
  selector: /rows/26
  label: sporulation
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000871
  path: curation/metpo-role-inventory.json
  selector: /rows/27
  label: spore forming
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000872
  path: curation/metpo-role-inventory.json
  selector: /rows/28
  label: non-spore forming
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000881
  path: curation/metpo-role-inventory.json
  selector: /rows/29
  label: cell length
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1000882
  path: curation/metpo-role-inventory.json
  selector: /rows/30
  label: cell width
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1002005
  path: curation/metpo-role-inventory.json
  selector: /rows/31
  label: Fermentation
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1002006
  path: curation/metpo-role-inventory.json
  selector: /rows/32
  label: Syntrophy
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1003000
  path: curation/metpo-role-inventory.json
  selector: /rows/33
  label: pH growth preference
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1003021
  path: curation/metpo-role-inventory.json
  selector: /rows/34
  label: pigmentation
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1004000
  path: curation/metpo-role-inventory.json
  selector: /rows/35
  label: pathogenic to host
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1004002
  path: curation/metpo-role-inventory.json
  selector: /rows/36
  label: animal pathogen
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1004003
  path: curation/metpo-role-inventory.json
  selector: /rows/37
  label: plant pathogen
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1004004
  path: curation/metpo-role-inventory.json
  selector: /rows/38
  label: human pathogen
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005001
  path: curation/metpo-role-inventory.json
  selector: /rows/39
  label: nitrification
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005010
  path: curation/metpo-role-inventory.json
  selector: /rows/40
  label: indole test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005011
  path: curation/metpo-role-inventory.json
  selector: /rows/41
  label: indole test positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005012
  path: curation/metpo-role-inventory.json
  selector: /rows/42
  label: indole test negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005013
  path: curation/metpo-role-inventory.json
  selector: /rows/43
  label: methyl red test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005014
  path: curation/metpo-role-inventory.json
  selector: /rows/44
  label: methyl red test positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005015
  path: curation/metpo-role-inventory.json
  selector: /rows/45
  label: methyl red test negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005016
  path: curation/metpo-role-inventory.json
  selector: /rows/46
  label: Voges-Proskauer test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005017
  path: curation/metpo-role-inventory.json
  selector: /rows/47
  label: Voges-Proskauer test positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005018
  path: curation/metpo-role-inventory.json
  selector: /rows/48
  label: Voges-Proskauer test negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005025
  path: curation/metpo-role-inventory.json
  selector: /rows/49
  label: hemolysis
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005026
  path: curation/metpo-role-inventory.json
  selector: /rows/50
  label: hemolytic
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005027
  path: curation/metpo-role-inventory.json
  selector: /rows/51
  label: non-hemolytic
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005038
  path: curation/metpo-role-inventory.json
  selector: /rows/52
  label: denitrification
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1005039
  path: curation/metpo-role-inventory.json
  selector: /rows/53
  label: nitrogen fixation
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007005
  path: curation/metpo-role-inventory.json
  selector: /rows/54
  label: flagellar arrangement
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007062
  path: curation/metpo-role-inventory.json
  selector: /rows/55
  label: colony morphology
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007070
  path: curation/metpo-role-inventory.json
  selector: /rows/56
  label: pressure tolerance
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007072
  path: curation/metpo-role-inventory.json
  selector: /rows/57
  label: radiation tolerance
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007073
  path: curation/metpo-role-inventory.json
  selector: /rows/58
  label: osmotic tolerance
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007074
  path: curation/metpo-role-inventory.json
  selector: /rows/59
  label: metal tolerance
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007076
  path: curation/metpo-role-inventory.json
  selector: /rows/60
  label: capsule presence
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007077
  path: curation/metpo-role-inventory.json
  selector: /rows/61
  label: biofilm formation capability
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007080
  path: curation/metpo-role-inventory.json
  selector: /rows/62
  label: catalase test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007081
  path: curation/metpo-role-inventory.json
  selector: /rows/63
  label: oxidase test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007082
  path: curation/metpo-role-inventory.json
  selector: /rows/64
  label: urease test
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007083
  path: curation/metpo-role-inventory.json
  selector: /rows/65
  label: catalase positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007084
  path: curation/metpo-role-inventory.json
  selector: /rows/66
  label: catalase negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007085
  path: curation/metpo-role-inventory.json
  selector: /rows/67
  label: oxidase positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007086
  path: curation/metpo-role-inventory.json
  selector: /rows/68
  label: oxidase negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007087
  path: curation/metpo-role-inventory.json
  selector: /rows/69
  label: urease positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007088
  path: curation/metpo-role-inventory.json
  selector: /rows/70
  label: urease negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007089
  path: curation/metpo-role-inventory.json
  selector: /rows/71
  label: coagulase activity
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007090
  path: curation/metpo-role-inventory.json
  selector: /rows/72
  label: coagulase positive
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007091
  path: curation/metpo-role-inventory.json
  selector: /rows/73
  label: coagulase negative
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:1007092
  path: curation/metpo-role-inventory.json
  selector: /rows/74
  label: xerophilic phenotype
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000002
  path: curation/metpo-role-inventory.json
  selector: /rows/75
  label: assimilates
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000003
  path: curation/metpo-role-inventory.json
  selector: /rows/76
  label: builds acid from
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000004
  path: curation/metpo-role-inventory.json
  selector: /rows/77
  label: builds base from
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000005
  path: curation/metpo-role-inventory.json
  selector: /rows/78
  label: builds gas from
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000006
  path: curation/metpo-role-inventory.json
  selector: /rows/79
  label: uses as carbon source
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000007
  path: curation/metpo-role-inventory.json
  selector: /rows/80
  label: degrades
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000008
  path: curation/metpo-role-inventory.json
  selector: /rows/81
  label: uses as electron acceptor
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000009
  path: curation/metpo-role-inventory.json
  selector: /rows/82
  label: uses as electron donor
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000010
  path: curation/metpo-role-inventory.json
  selector: /rows/83
  label: uses as energy source
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000011
  path: curation/metpo-role-inventory.json
  selector: /rows/84
  label: ferments
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000012
  path: curation/metpo-role-inventory.json
  selector: /rows/85
  label: uses for growth
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000013
  path: curation/metpo-role-inventory.json
  selector: /rows/86
  label: hydrolyzes
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000014
  path: curation/metpo-role-inventory.json
  selector: /rows/87
  label: uses as nitrogen source
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000016
  path: curation/metpo-role-inventory.json
  selector: /rows/88
  label: oxidizes
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000017
  path: curation/metpo-role-inventory.json
  selector: /rows/89
  label: reduces
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000018
  path: curation/metpo-role-inventory.json
  selector: /rows/90
  label: requires for growth
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000019
  path: curation/metpo-role-inventory.json
  selector: /rows/91
  label: uses for respiration
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000020
  path: curation/metpo-role-inventory.json
  selector: /rows/92
  label: uses as sulfur source
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000043
  path: curation/metpo-role-inventory.json
  selector: /rows/93
  label: uses for aerobic growth
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000049
  path: curation/metpo-role-inventory.json
  selector: /rows/94
  label: uses for anaerobic growth
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000051
  path: curation/metpo-role-inventory.json
  selector: /rows/95
  label: uses for anaerobic growth with light
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000064
  path: curation/metpo-role-inventory.json
  selector: /rows/96
  label: tolerates
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000065
  path: curation/metpo-role-inventory.json
  selector: /rows/97
  label: does not tolerate
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000200
  path: curation/metpo-role-inventory.json
  selector: /rows/98
  label: disproportionates
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000202
  path: curation/metpo-role-inventory.json
  selector: /rows/99
  label: produces
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000210
  path: curation/metpo-role-inventory.json
  selector: /rows/100
  label: accumulates
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000302
  path: curation/metpo-role-inventory.json
  selector: /rows/101
  label: shows activity of
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000517
  path: curation/metpo-role-inventory.json
  selector: /rows/102
  label: grows in
  kind: snapshot_row
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: curation/metpo-role-inventory.json
    role: maintained bounded ontology selection and role inventory
- target_id: selection:METPO:2000601
  path: curation/metpo-role-inventory.json
  selector: /rows/103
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
  summary: ruff passed, assaymech validate passed 197 records, seed_audit returned
    197/104/171/4, pytest 300 passed and 3 skipped.
  target_ids:
  - AssayMech:agar-dilution-mic-assay
  - AssayMech:ames-salmonella-reverse-mutation-assay
  - AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:antifungal-broth-microdilution-mic-assay
  - AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay
  - AssayMech:bioelectrochemical-chronoamperometry-eet-assay
  - AssayMech:biofilm-persister-biphasic-time-kill-assay
  - AssayMech:calcofluor-white-fungal-cell-wall-stain-assay
  - AssayMech:carba-np-colorimetric-carbapenemase-assay
  - AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay
  - AssayMech:chemostat-steady-state-exopolymer-yield-assay
  - AssayMech:chromate-reduction-diphenylcarbazide-assay
  - AssayMech:clsm-live-dead-biofilm-3d-architecture-assay
  - AssayMech:coaggregation-spectrophotometric-assay
  - AssayMech:cobalt60-gamma-radiation-cfu-survival-assay
  - AssayMech:d-zone-inducible-clindamycin-resistance-assay
  - AssayMech:dual-boncat-click-translational-activity-assay
  - AssayMech:dual-culture-antifungal-antagonism-plate-assay
  - AssayMech:elastin-congo-red-elastase-assay
  - AssayMech:epithelial-cell-adhesion-cfu-assay
  - AssayMech:fibrin-plate-fibrinolytic-assay
  - AssayMech:galleria-mellonella-larvae-virulence-survival-assay
  - AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay
  - AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay
  - AssayMech:hoechst-33342-polyphosphate-fluorometric-assay
  - AssayMech:luria-delbruck-fluctuation-mutation-rate-assay
  - AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay
  - AssayMech:manganese-oxidation-leucoberbelin-blue-assay
  - AssayMech:methylotrophic-methanol-sole-carbon-growth-assay
  - AssayMech:microaerobic-iron-oxidation-gradient-tube-assay
  - AssayMech:mitomycin-c-prophage-induction-plaque-assay
  - AssayMech:nile-red-pha-granule-fluorescence-assay
  - AssayMech:pairwise-relative-fitness-competition-assay
  - AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay
  - AssayMech:phage-spot-host-range-eop-assay
  - AssayMech:phage-transduction-frequency-cfu-pfu-assay
  - AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay
  - AssayMech:pma-viability-qpcr-ddpcr-assay
  - AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay
  - AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay
  - AssayMech:slide-coagulase-clumping-factor-assay
  - AssayMech:sole-sulfur-source-minimal-growth-assay
  - AssayMech:split-plate-volatile-antagonism-assay
  - AssayMech:syntrophic-propionate-methanogenesis-coculture-assay
  - AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay
  - AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay
  - AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay
  - AssayMech:zinc-oxide-agar-solubilization-plate-assay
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
  - selection:METPO:1000805
  - selection:METPO:1000806
  - selection:METPO:1000844
  - selection:METPO:1000845
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1002005
  - selection:METPO:1002006
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1004000
  - selection:METPO:1004002
  - selection:METPO:1004003
  - selection:METPO:1004004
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
  - selection:METPO:2000020
  - selection:METPO:2000043
  - selection:METPO:2000049
  - selection:METPO:2000051
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000200
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  - selection:METPO:2000601
  evidence_ids:
  - native-gate-c6a4d40
- check_id: just-check-vendored
  name: Governed vendored artifact sync verification
  status: passed
  required: true
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  summary: All 22 governed artifacts matched the pinned claw revision.
  target_ids:
  - AssayMech:agar-dilution-mic-assay
  - AssayMech:ames-salmonella-reverse-mutation-assay
  - AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:antifungal-broth-microdilution-mic-assay
  - AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay
  - AssayMech:bioelectrochemical-chronoamperometry-eet-assay
  - AssayMech:biofilm-persister-biphasic-time-kill-assay
  - AssayMech:calcofluor-white-fungal-cell-wall-stain-assay
  - AssayMech:carba-np-colorimetric-carbapenemase-assay
  - AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay
  - AssayMech:chemostat-steady-state-exopolymer-yield-assay
  - AssayMech:chromate-reduction-diphenylcarbazide-assay
  - AssayMech:clsm-live-dead-biofilm-3d-architecture-assay
  - AssayMech:coaggregation-spectrophotometric-assay
  - AssayMech:cobalt60-gamma-radiation-cfu-survival-assay
  - AssayMech:d-zone-inducible-clindamycin-resistance-assay
  - AssayMech:dual-boncat-click-translational-activity-assay
  - AssayMech:dual-culture-antifungal-antagonism-plate-assay
  - AssayMech:elastin-congo-red-elastase-assay
  - AssayMech:epithelial-cell-adhesion-cfu-assay
  - AssayMech:fibrin-plate-fibrinolytic-assay
  - AssayMech:galleria-mellonella-larvae-virulence-survival-assay
  - AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay
  - AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay
  - AssayMech:hoechst-33342-polyphosphate-fluorometric-assay
  - AssayMech:luria-delbruck-fluctuation-mutation-rate-assay
  - AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay
  - AssayMech:manganese-oxidation-leucoberbelin-blue-assay
  - AssayMech:methylotrophic-methanol-sole-carbon-growth-assay
  - AssayMech:microaerobic-iron-oxidation-gradient-tube-assay
  - AssayMech:mitomycin-c-prophage-induction-plaque-assay
  - AssayMech:nile-red-pha-granule-fluorescence-assay
  - AssayMech:pairwise-relative-fitness-competition-assay
  - AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay
  - AssayMech:phage-spot-host-range-eop-assay
  - AssayMech:phage-transduction-frequency-cfu-pfu-assay
  - AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay
  - AssayMech:pma-viability-qpcr-ddpcr-assay
  - AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay
  - AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay
  - AssayMech:slide-coagulase-clumping-factor-assay
  - AssayMech:sole-sulfur-source-minimal-growth-assay
  - AssayMech:split-plate-volatile-antagonism-assay
  - AssayMech:syntrophic-propionate-methanogenesis-coculture-assay
  - AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay
  - AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay
  - AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay
  - AssayMech:zinc-oxide-agar-solubilization-plate-assay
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
  - selection:METPO:1000805
  - selection:METPO:1000806
  - selection:METPO:1000844
  - selection:METPO:1000845
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1002005
  - selection:METPO:1002006
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1004000
  - selection:METPO:1004002
  - selection:METPO:1004003
  - selection:METPO:1004004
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
  - selection:METPO:2000020
  - selection:METPO:2000043
  - selection:METPO:2000049
  - selection:METPO:2000051
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000200
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  - selection:METPO:2000601
  evidence_ids:
  - vendored-and-template-gates-c6a4d40
- check_id: just-check-template
  name: Template decisions and workflow profile validation
  status: passed
  required: true
  command: just check-template
  exit_code: 0
  expected_exit_code: 0
  summary: Template status=current and inert workflow profile valid.
  target_ids:
  - AssayMech:agar-dilution-mic-assay
  - AssayMech:ames-salmonella-reverse-mutation-assay
  - AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:antifungal-broth-microdilution-mic-assay
  - AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay
  - AssayMech:bioelectrochemical-chronoamperometry-eet-assay
  - AssayMech:biofilm-persister-biphasic-time-kill-assay
  - AssayMech:calcofluor-white-fungal-cell-wall-stain-assay
  - AssayMech:carba-np-colorimetric-carbapenemase-assay
  - AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay
  - AssayMech:chemostat-steady-state-exopolymer-yield-assay
  - AssayMech:chromate-reduction-diphenylcarbazide-assay
  - AssayMech:clsm-live-dead-biofilm-3d-architecture-assay
  - AssayMech:coaggregation-spectrophotometric-assay
  - AssayMech:cobalt60-gamma-radiation-cfu-survival-assay
  - AssayMech:d-zone-inducible-clindamycin-resistance-assay
  - AssayMech:dual-boncat-click-translational-activity-assay
  - AssayMech:dual-culture-antifungal-antagonism-plate-assay
  - AssayMech:elastin-congo-red-elastase-assay
  - AssayMech:epithelial-cell-adhesion-cfu-assay
  - AssayMech:fibrin-plate-fibrinolytic-assay
  - AssayMech:galleria-mellonella-larvae-virulence-survival-assay
  - AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay
  - AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay
  - AssayMech:hoechst-33342-polyphosphate-fluorometric-assay
  - AssayMech:luria-delbruck-fluctuation-mutation-rate-assay
  - AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay
  - AssayMech:manganese-oxidation-leucoberbelin-blue-assay
  - AssayMech:methylotrophic-methanol-sole-carbon-growth-assay
  - AssayMech:microaerobic-iron-oxidation-gradient-tube-assay
  - AssayMech:mitomycin-c-prophage-induction-plaque-assay
  - AssayMech:nile-red-pha-granule-fluorescence-assay
  - AssayMech:pairwise-relative-fitness-competition-assay
  - AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay
  - AssayMech:phage-spot-host-range-eop-assay
  - AssayMech:phage-transduction-frequency-cfu-pfu-assay
  - AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay
  - AssayMech:pma-viability-qpcr-ddpcr-assay
  - AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay
  - AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay
  - AssayMech:slide-coagulase-clumping-factor-assay
  - AssayMech:sole-sulfur-source-minimal-growth-assay
  - AssayMech:split-plate-volatile-antagonism-assay
  - AssayMech:syntrophic-propionate-methanogenesis-coculture-assay
  - AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay
  - AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay
  - AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay
  - AssayMech:zinc-oxide-agar-solubilization-plate-assay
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
  - selection:METPO:1000805
  - selection:METPO:1000806
  - selection:METPO:1000844
  - selection:METPO:1000845
  - selection:METPO:1000870
  - selection:METPO:1000871
  - selection:METPO:1000872
  - selection:METPO:1000881
  - selection:METPO:1000882
  - selection:METPO:1002005
  - selection:METPO:1002006
  - selection:METPO:1003000
  - selection:METPO:1003021
  - selection:METPO:1004000
  - selection:METPO:1004002
  - selection:METPO:1004003
  - selection:METPO:1004004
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
  - selection:METPO:2000020
  - selection:METPO:2000043
  - selection:METPO:2000049
  - selection:METPO:2000051
  - selection:METPO:2000064
  - selection:METPO:2000065
  - selection:METPO:2000200
  - selection:METPO:2000202
  - selection:METPO:2000210
  - selection:METPO:2000302
  - selection:METPO:2000517
  - selection:METPO:2000601
  evidence_ids:
  - vendored-and-template-gates-c6a4d40
- check_id: site-build-and-check
  name: Static catalogue build and integrity verification
  status: passed
  required: true
  command: just build-site && just check-site
  exit_code: 0
  expected_exit_code: 0
  summary: Built 198 pages for 197 assay records with valid bound file hashes and
    local links/fragments.
  target_ids:
  - AssayMech:agar-dilution-mic-assay
  - AssayMech:ames-salmonella-reverse-mutation-assay
  - AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:antifungal-broth-microdilution-mic-assay
  - AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay
  - AssayMech:bioelectrochemical-chronoamperometry-eet-assay
  - AssayMech:biofilm-persister-biphasic-time-kill-assay
  - AssayMech:calcofluor-white-fungal-cell-wall-stain-assay
  - AssayMech:carba-np-colorimetric-carbapenemase-assay
  - AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay
  - AssayMech:chemostat-steady-state-exopolymer-yield-assay
  - AssayMech:chromate-reduction-diphenylcarbazide-assay
  - AssayMech:clsm-live-dead-biofilm-3d-architecture-assay
  - AssayMech:coaggregation-spectrophotometric-assay
  - AssayMech:cobalt60-gamma-radiation-cfu-survival-assay
  - AssayMech:d-zone-inducible-clindamycin-resistance-assay
  - AssayMech:dual-boncat-click-translational-activity-assay
  - AssayMech:dual-culture-antifungal-antagonism-plate-assay
  - AssayMech:elastin-congo-red-elastase-assay
  - AssayMech:epithelial-cell-adhesion-cfu-assay
  - AssayMech:fibrin-plate-fibrinolytic-assay
  - AssayMech:galleria-mellonella-larvae-virulence-survival-assay
  - AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay
  - AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay
  - AssayMech:hoechst-33342-polyphosphate-fluorometric-assay
  - AssayMech:luria-delbruck-fluctuation-mutation-rate-assay
  - AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay
  - AssayMech:manganese-oxidation-leucoberbelin-blue-assay
  - AssayMech:methylotrophic-methanol-sole-carbon-growth-assay
  - AssayMech:microaerobic-iron-oxidation-gradient-tube-assay
  - AssayMech:mitomycin-c-prophage-induction-plaque-assay
  - AssayMech:nile-red-pha-granule-fluorescence-assay
  - AssayMech:pairwise-relative-fitness-competition-assay
  - AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay
  - AssayMech:phage-spot-host-range-eop-assay
  - AssayMech:phage-transduction-frequency-cfu-pfu-assay
  - AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay
  - AssayMech:pma-viability-qpcr-ddpcr-assay
  - AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay
  - AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay
  - AssayMech:slide-coagulase-clumping-factor-assay
  - AssayMech:sole-sulfur-source-minimal-growth-assay
  - AssayMech:split-plate-volatile-antagonism-assay
  - AssayMech:syntrophic-propionate-methanogenesis-coculture-assay
  - AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay
  - AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay
  - AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay
  - AssayMech:zinc-oxide-agar-solubilization-plate-assay
  evidence_ids:
  - site-build-check-c6a4d40
evidence:
- evidence_id: src-abouelfetouh-2019-pmc6868752
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6868752/
  locator: PMCID PMC6868752; DOI 10.1186/s13756-019-0611-6; projection curation/sources/abouelfetouh-2019-pmc6868752.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC6868752, 151688 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/abouelfetouh-2019-pmc6868752.json.
  snapshot_sha256: 2c95255bedbf58466835f96a8d399c841e8f66891426a5664550a7723f2bfa97
- evidence_id: src-an-2026-pmc13729200
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13729200/
  locator: PMCID PMC13729200; DOI 10.1128/spectrum.01825-26; projection curation/sources/an-2026-pmc13729200.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13729200, 127622 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/an-2026-pmc13729200.json.
  snapshot_sha256: db8ce0b42fe6791962d0abd7b0e9ef4b86a0a674d3fa5dd14f3ca0e31f11e19e
- evidence_id: src-avila-cabre-2023-pmc10655335
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10655335/
  locator: PMCID PMC10655335; DOI 10.1186/s12934-023-02241-9; projection curation/sources/avila-cabre-2023-pmc10655335.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC10655335, 191660 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/avila-cabre-2023-pmc10655335.json.
  snapshot_sha256: 6ac332b2560b365c5bc883db6391b398f366652c75f5b4313261b8099897e6af
- evidence_id: src-azzam-2023-pmc10920565
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10920565/
  locator: PMCID PMC10920565; DOI 10.1007/s42770-023-01177-x; projection curation/sources/azzam-2023-pmc10920565.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC10920565, 99757 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/azzam-2023-pmc10920565.json.
  snapshot_sha256: 2013421fa0023cc21b3b82af1588085392e9f296acf555d62d6dc61f8250f308
- evidence_id: src-baran-2023-pmc10916352
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10916352/
  locator: PMCID PMC10916352; DOI 10.1177/10915818231215692; projection curation/sources/baran-2023-pmc10916352.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC10916352, 132304 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/baran-2023-pmc10916352.json.
  snapshot_sha256: 0de3d3d428bb2b072dfff3a376a960ba02741c5e19407befaff4c017fcbb91dc
- evidence_id: src-bowring-2022-pmc8826898
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC8826898/
  locator: PMCID PMC8826898; DOI 10.1128/spectrum.02423-21; projection curation/sources/bowring-2022-pmc8826898.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC8826898, 104981 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/bowring-2022-pmc8826898.json.
  snapshot_sha256: 52c3c584421f64fe9e16abe543f95a61bf1ea989345603ab6e575ef854cf321d
- evidence_id: src-cherbuin-2025-pmc12929009
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12929009/
  locator: PMCID PMC12929009; DOI 10.1177/26416549251386042; projection curation/sources/cherbuin-2025-pmc12929009.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12929009, 143282 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/cherbuin-2025-pmc12929009.json.
  snapshot_sha256: a6dbed581b45e852abf2d84ac9713eae324c4d3dd76e3e88536268dac8821285
- evidence_id: src-dallastella-2026-pmc13645139
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13645139/
  locator: PMCID PMC13645139; DOI 10.1099/jmm.0.002205; projection curation/sources/dallastella-2026-pmc13645139.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13645139, 99786 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/dallastella-2026-pmc13645139.json.
  snapshot_sha256: 8f49e5c1ed220ac9680c75ef6521d19cc13b334f21d9c3cdc2d8a2e7284a7bd8
- evidence_id: src-doloman-2024-pmc10787695
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10787695/
  locator: PMCID PMC10787695; DOI 10.1007/s00253-023-12955-w; projection curation/sources/doloman-2024-pmc10787695.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC10787695, 167693 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/doloman-2024-pmc10787695.json.
  snapshot_sha256: 266566cd0f5d0dd3bf5596a61cd04d0f33e0a93c4a60b907c5e6379e23a2e330
- evidence_id: src-fabisch-2013-pmc3866512
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3866512/
  locator: PMCID PMC3866512; DOI 10.3389/fmicb.2013.00390; projection curation/sources/fabisch-2013-pmc3866512.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC3866512, 174554 bytes, license
    CC-BY-3.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/fabisch-2013-pmc3866512.json.
  snapshot_sha256: 7c9d15eaacda6357f21166bdf0e2bcc64bbd8730121500c29ce88ed82eec9ec5
- evidence_id: src-fones-2026-pmc13343836
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13343836/
  locator: PMCID PMC13343836; DOI 10.1128/mbio.01079-26; projection curation/sources/fones-2026-pmc13343836.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13343836, 101251 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/fones-2026-pmc13343836.json.
  snapshot_sha256: 7a5354e73f480d5742538089c048364cf635b233c89160a201c1b767b711d0bb
- evidence_id: src-g-c-2026-pmc13492134
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13492134/
  locator: PMCID PMC13492134; DOI 10.1128/jb.00223-26; projection curation/sources/g-c-2026-pmc13492134.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13492134, 183792 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/g-c-2026-pmc13492134.json.
  snapshot_sha256: d70284dc937ebc1eb95907d41ae2581a9cc021c87d410aa40196a3fc6974b97c
- evidence_id: src-gindt-2024-pmc11405475
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC11405475/
  locator: PMCID PMC11405475; DOI 10.1007/s00253-024-13303-2; projection curation/sources/gindt-2024-pmc11405475.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC11405475, 162612 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/gindt-2024-pmc11405475.json.
  snapshot_sha256: 6606faaa3b144a3aa2027197077fb041f106b5b5886ee3f57e597b1a00d93965
- evidence_id: src-hennessa-2025-pmc12507995
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12507995/
  locator: PMCID PMC12507995; DOI 10.1007/s00253-025-13597-w; projection curation/sources/hennessa-2025-pmc12507995.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12507995, 148807 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/hennessa-2025-pmc12507995.json.
  snapshot_sha256: 28e5492ef41cfec83b0621ef4154f681792f4270e4d1ea4f768496b1b3acf42d
- evidence_id: src-hughes-2025-pmc12186936
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12186936/
  locator: PMCID PMC12186936; DOI 10.1371/journal.pone.0327115; projection curation/sources/hughes-2025-pmc12186936.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12186936, 116409 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/hughes-2025-pmc12186936.json.
  snapshot_sha256: 4a4890feb6f4a5594397e2454b6bb93d3b3e2aeb1fa50d5e99d15358a270b234
- evidence_id: src-ji-2026-pmc13119494
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13119494/
  locator: PMCID PMC13119494; DOI 10.3390/microorganisms14040758; projection curation/sources/ji-2026-pmc13119494.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13119494, 141683 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/ji-2026-pmc13119494.json.
  snapshot_sha256: 1e047127642b5439a2eee623fdcf3a8ec690930824667c3261280f39b3678036
- evidence_id: src-jia-2021-pmc10077247
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10077247/
  locator: PMCID PMC10077247; DOI 10.1007/s42995-021-00098-8; projection curation/sources/jia-2021-pmc10077247.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC10077247, 122760 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/jia-2021-pmc10077247.json.
  snapshot_sha256: 721ca6d4c99b057d04e8b4d51efca4ab7ad9d0dfcc0755e2fa8e89a37ffa4130
- evidence_id: src-kalvelage-2011-pmc3247244
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3247244/
  locator: PMCID PMC3247244; DOI 10.1371/journal.pone.0029299; projection curation/sources/kalvelage-2011-pmc3247244.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC3247244, 182020 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/kalvelage-2011-pmc3247244.json.
  snapshot_sha256: fc04b281b79464735ee58850cb21eed091eaae6119399d78aaeb8be65b9bd0ef
- evidence_id: src-katayama-2026-pmc13077300
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13077300/
  locator: PMCID PMC13077300; DOI 10.1093/ismejo/wrag059; projection curation/sources/katayama-2026-pmc13077300.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13077300, 150674 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/katayama-2026-pmc13077300.json.
  snapshot_sha256: d93b8eae2e0b0aa11da16de42fb3de236a2651d47ba035d319edb33d251ff3df
- evidence_id: src-khan-2026-pmc13340146
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13340146/
  locator: PMCID PMC13340146; DOI 10.1128/spectrum.00248-26; projection curation/sources/khan-2026-pmc13340146.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13340146, 189132 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/khan-2026-pmc13340146.json.
  snapshot_sha256: dc159ebf9c7fedb77d88a91f1958654f57a03084c9644101b73d8c9f0809971e
- evidence_id: src-khatun-2023-pmc10536470
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10536470/
  locator: PMCID PMC10536470; DOI 10.1093/jimb/kuad028; projection curation/sources/khatun-2023-pmc10536470.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC10536470, 114566 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/khatun-2023-pmc10536470.json.
  snapshot_sha256: 813c5a5b382a38a65ae58b133988b4fab299ba081daed82b98201b8080996c24
- evidence_id: src-kummel-2016-pmc5061776
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5061776/
  locator: PMCID PMC5061776; DOI 10.3389/fmicb.2016.01603; projection curation/sources/kummel-2016-pmc5061776.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC5061776, 131603 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/kummel-2016-pmc5061776.json.
  snapshot_sha256: 3901fd8b2a75d9e76e45c60e160cc2462a5c3924d9da9fe46acdffa7c1b26707
- evidence_id: src-ley-2023-pmc10269927
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10269927/
  locator: PMCID PMC10269927; DOI 10.1128/spectrum.04424-22; projection curation/sources/ley-2023-pmc10269927.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC10269927, 152526 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/ley-2023-pmc10269927.json.
  snapshot_sha256: 43e202da0ab725e9515da886afbb3fa0913859bc170d36bcb8dc45444c0e766c
- evidence_id: src-lutz-2026-pmc13436325
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13436325/
  locator: PMCID PMC13436325; DOI 10.1128/spectrum.00969-26; projection curation/sources/lutz-2026-pmc13436325.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13436325, 125795 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/lutz-2026-pmc13436325.json.
  snapshot_sha256: 106f19d61dd1cad176a232b212bc5b9b6a6efde8b4892e66c9fec962b39a254a
- evidence_id: src-mahmoud-2024-pmc11302069
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC11302069/
  locator: PMCID PMC11302069; DOI 10.1128/spectrum.00422-24; projection curation/sources/mahmoud-2024-pmc11302069.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC11302069, 238330 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/mahmoud-2024-pmc11302069.json.
  snapshot_sha256: b90bfd94a0281a5ca68b8ff22675a346e8f67aec43db112f5df5f63ee33ab9fc
- evidence_id: src-mankel-2026-pmc13188899
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13188899/
  locator: PMCID PMC13188899; DOI 10.1128/aem.02391-25; projection curation/sources/mankel-2026-pmc13188899.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13188899, 176917 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/mankel-2026-pmc13188899.json.
  snapshot_sha256: dc41aab9394d5a06c9bb8a720079f76e02cf732da1b8a52e882040018c541a27
- evidence_id: src-mann-2026-pmc13825964
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13825964/
  locator: PMCID PMC13825964; DOI 10.1128/aac.00698-26; projection curation/sources/mann-2026-pmc13825964.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13825964, 246556 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/mann-2026-pmc13825964.json.
  snapshot_sha256: f8f19aaadbcb69dde0a24b708ae6ca94743e9b2a95d7044ae619bcf6ea12a7ca
- evidence_id: src-miller-2026-pmc13786953
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13786953/
  locator: PMCID PMC13786953; DOI 10.1021/acsomega.6c08389; projection curation/sources/miller-2026-pmc13786953.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13786953, 98718 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/miller-2026-pmc13786953.json.
  snapshot_sha256: 455fdcd017e2228cadf7843caa836568e5046b89be535b36a34efe87d4ca8d22
- evidence_id: src-munir-2026-pmc12852162
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12852162/
  locator: PMCID PMC12852162; DOI 10.1007/s00253-026-13714-3; projection curation/sources/munir-2026-pmc12852162.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12852162, 144607 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/munir-2026-pmc12852162.json.
  snapshot_sha256: 73415427b19f6531a4ab3276cbe66ada4b7f78691eed3e702c22500b80c56428
- evidence_id: src-pan-2026-pmc13712858
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13712858/
  locator: PMCID PMC13712858; DOI 10.1128/aac.00650-26; projection curation/sources/pan-2026-pmc13712858.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13712858, 98480 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/pan-2026-pmc13712858.json.
  snapshot_sha256: 2d1addba4ff1437176e971b3b5a9103329bed48b28b7a25721a74ab77993fa48
- evidence_id: src-pipes-2025-pmc12085384
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12085384/
  locator: PMCID PMC12085384; DOI 10.1007/s00203-025-04354-8; projection curation/sources/pipes-2025-pmc12085384.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12085384, 209875 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/pipes-2025-pmc12085384.json.
  snapshot_sha256: b9860938b1484fe9ad7ffd8106072a51b24fff2502595b017807229f17f58768
- evidence_id: src-radchenkova-2020-pmc7762148
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7762148/
  locator: PMCID PMC7762148; DOI 10.3390/microorganisms8121935; projection curation/sources/radchenkova-2020-pmc7762148.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC7762148, 82987 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/radchenkova-2020-pmc7762148.json.
  snapshot_sha256: ccf4478d6c1c094960755f3d0f3708bb33f545cb9ca0c47650d76d49ce8ed5fc
- evidence_id: src-ram-talib-2019-pmc6556361
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6556361/
  locator: PMCID PMC6556361; DOI 10.1155/2019/5785387; projection curation/sources/ram-talib-2019-pmc6556361.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC6556361, 127864 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/ram-talib-2019-pmc6556361.json.
  snapshot_sha256: dff4302fde1745384b2a5dfb3f86e2cedbdd52955abf4852d4bea3b300e1b0d9
- evidence_id: src-salpadoru-2025-pmc12632274
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12632274/
  locator: PMCID PMC12632274; DOI 10.1128/jb.00189-25; projection curation/sources/salpadoru-2025-pmc12632274.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12632274, 390079 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/salpadoru-2025-pmc12632274.json.
  snapshot_sha256: 57447dd69dd4b9c8bd36d4d0a9ca5101b6007c04db39b2330f2da507fd7ea6ae
- evidence_id: src-sobol-2026-pmc13436075
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13436075/
  locator: PMCID PMC13436075; DOI 10.1128/spectrum.00286-26; projection curation/sources/sobol-2026-pmc13436075.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13436075, 165149 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/sobol-2026-pmc13436075.json.
  snapshot_sha256: 9a03ece6279c1583431e975de4a7828d91683c56a1b32c037bc62188f94cc181
- evidence_id: src-souza-2026-pmc13687208
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13687208/
  locator: PMCID PMC13687208; DOI 10.1007/s00284-026-05197-2; projection curation/sources/souza-2026-pmc13687208.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13687208, 139012 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/souza-2026-pmc13687208.json.
  snapshot_sha256: 81a448591b82571efb5810cb560bd04f7d62f7fdc531e764e037836348fcd8b1
- evidence_id: src-stulanovic-2025-pmc12542781
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12542781/
  locator: PMCID PMC12542781; DOI 10.1128/aem.00863-25; projection curation/sources/stulanovic-2025-pmc12542781.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12542781, 207816 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/stulanovic-2025-pmc12542781.json.
  snapshot_sha256: 9e7fcffc8703a90fe3bf38ecf11786f870e201edb3ff3ac2fe83d6622331dbb3
- evidence_id: src-tenkanen-2026-pmc13020758
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13020758/
  locator: PMCID PMC13020758; DOI 10.1371/journal.pcbi.1014087; projection curation/sources/tenkanen-2026-pmc13020758.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13020758, 183331 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/tenkanen-2026-pmc13020758.json.
  snapshot_sha256: a9fbd13fa906de599c499abefe3366505a1c27708cce230dbad596b2d65b50e1
- evidence_id: src-timsina-2020-pmc7787115
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7787115/
  locator: PMCID PMC7787115; DOI 10.2144/fsoa-2020-0092; projection curation/sources/timsina-2020-pmc7787115.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC7787115, 80391 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/timsina-2020-pmc7787115.json.
  snapshot_sha256: 3a996607cf776fd52c39637b6f1218c1f213b0cc48f16de9867e132d3ac34e31
- evidence_id: src-wang-2022-pmc9788042
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC9788042/
  locator: PMCID PMC9788042; DOI 10.3390/microorganisms10122515; projection curation/sources/wang-2022-pmc9788042.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC9788042, 118208 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/wang-2022-pmc9788042.json.
  snapshot_sha256: 3814b03fcb2283e1b2cb3cf4e54885f62644c529ef8b6a5f5e51422792e7474a
- evidence_id: src-wirachman-2024-pmc11658703
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC11658703/
  locator: PMCID PMC11658703; DOI 10.1371/journal.pgen.1011417; projection curation/sources/wirachman-2024-pmc11658703.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC11658703, 250326 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/wirachman-2024-pmc11658703.json.
  snapshot_sha256: 34e9645141abebba4e48bb154445e78837d398394e1be14b3cc371af35cb68fc
- evidence_id: src-won-2025-pmc12688033
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12688033/
  locator: PMCID PMC12688033; DOI 10.1099/ijsem.0.006996; projection curation/sources/won-2025-pmc12688033.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12688033, 93989 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/won-2025-pmc12688033.json.
  snapshot_sha256: 6fed6d5c2df2fbd392b947beb32550921652d7a84b6c78a7bf20ad2903a7f263
- evidence_id: src-xu-2024-pmc11708043
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC11708043/
  locator: PMCID PMC11708043; DOI 10.1128/mbio.02675-24; projection curation/sources/xu-2024-pmc11708043.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC11708043, 147585 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/xu-2024-pmc11708043.json.
  snapshot_sha256: a33714d8a6246df3ad9ad41ce40ff5705d66a4ab535e6b61a02de2ba1be7b150
- evidence_id: src-yan-2021-pmc8353737
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC8353737/
  locator: PMCID PMC8353737; DOI 10.1186/s12896-021-00708-4; projection curation/sources/yan-2021-pmc8353737.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC8353737, 87247 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/yan-2021-pmc8353737.json.
  snapshot_sha256: a6b9d255df0c9d336111276e52470922b718243371efb19558923129262395c4
- evidence_id: src-yan-2022-pmc9047365
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC9047365/
  locator: PMCID PMC9047365; DOI 10.1186/s12934-022-01794-5; projection curation/sources/yan-2022-pmc9047365.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC9047365, 101735 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/yan-2022-pmc9047365.json.
  snapshot_sha256: 2fcd955ff1c870c515ce0ec22e44723900068c8a1e452b7af0d68decdb6e067c
- evidence_id: src-yang-2023-pmc10288211
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10288211/
  locator: PMCID PMC10288211; DOI 10.3389/fmicb.2023.1149981; projection curation/sources/yang-2023-pmc10288211.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC10288211, 111025 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/yang-2023-pmc10288211.json.
  snapshot_sha256: 39f67988794d24dd7d6600e84961896814dc6908ca90aeb5d1e0722e7eac63fc
- evidence_id: src-yang-2025-pmc12269051
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12269051/
  locator: PMCID PMC12269051; DOI 10.1080/20002297.2025.2533174; projection curation/sources/yang-2025-pmc12269051.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC12269051, 97649 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/yang-2025-pmc12269051.json.
  snapshot_sha256: 20dde092ac659d9d1aedd614d416b5b3d51e1892d92d824385fc6ef7185a8f0f
- evidence_id: src-yousfi-2026-pmc13352529
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13352529/
  locator: PMCID PMC13352529; DOI 10.1093/ismejo/wrag149; projection curation/sources/yousfi-2026-pmc13352529.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC13352529, 177972 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/yousfi-2026-pmc13352529.json.
  snapshot_sha256: 8c6f1c57fe3752a33095bd3e2be01b35efd908467c6cfaea25b3119fd197abb6
- evidence_id: src-zhuo-2019-pmc7033078
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7033078/
  locator: PMCID PMC7033078; DOI 10.1007/s10482-019-01347-8; projection curation/sources/zhuo-2019-pmc7033078.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independently audited raw PMC JATS XML (PMC7033078, 114591 bytes, license
    CC-BY-4.0) against cited xml:#<id> sections, tables, permissions, and projection
    curation/sources/zhuo-2019-pmc7033078.json.
  snapshot_sha256: 07cd465a2fb34f12b53c49e4665e13f7219df06663688d4f351ff6e78f7ff5aa
- evidence_id: metpo-METPO-1000127
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/702
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000127
    (GC content, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000429
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1004
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000429
    (GC low, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000430
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1005
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000430
    (GC mid1, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000431
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1006
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000431
    (GC mid2, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000432
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1007
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000432
    (GC high, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000531
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1105
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000531
    (pH phenotype with numerical limits, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000532
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1106
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000532
    (salinity phenotype with numerical limits, entity_type=CLASS, property_type=None,
    role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000533
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1107
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000533
    (temperature phenotype with numerical limits, entity_type=CLASS, property_type=None,
    role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000601
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1111
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000601
    (oxygen preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000613
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1123
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000613
    (temperature preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000629
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1139
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000629
    (halophily preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000631
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1141
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000631
    (trophic type, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000666
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1176
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000666
    (cell shape, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000697
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1207
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000697
    (gram stain, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000698
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1208
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000698
    (gram positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000699
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1209
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000699
    (gram negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000700
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1210
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000700
    (gram variable, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000701
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1211
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000701
    (motility, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000702
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1212
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000702
    (motile, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000703
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1213
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000703
    (non motile, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000801
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1221
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000801
    (Aerobic respiration, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000802
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1222
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000802
    (Anaerobic respiration, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000805
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1225
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000805
    (Electron transfer, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000806
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1226
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000806
    (Disproportionation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000844
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1264
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000844
    (Methanogenesis, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000845
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1265
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000845
    (Acetogenesis, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000870
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1290
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000870
    (sporulation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000871
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1291
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000871
    (spore forming, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000872
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1292
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000872
    (non-spore forming, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000881
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1293
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000881
    (cell length, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1000882
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1294
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1000882
    (cell width, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1002005
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1337
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1002005
    (Fermentation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1002006
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1338
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1002006
    (Syntrophy, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1003000
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1373
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1003000
    (pH growth preference, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1003021
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1383
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1003021
    (pigmentation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1004000
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1394
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1004000
    (pathogenic to host, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1004002
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1395
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1004002
    (animal pathogen, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1004003
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1396
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1004003
    (plant pathogen, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1004004
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1397
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1004004
    (human pathogen, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005001
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1399
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005001
    (nitrification, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005010
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1400
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005010
    (indole test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005011
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1401
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005011
    (indole test positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005012
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1402
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005012
    (indole test negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005013
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1403
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005013
    (methyl red test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005014
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1404
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005014
    (methyl red test positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005015
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1405
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005015
    (methyl red test negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005016
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1406
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005016
    (Voges-Proskauer test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005017
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1407
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005017
    (Voges-Proskauer test positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005018
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1408
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005018
    (Voges-Proskauer test negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005025
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1410
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005025
    (hemolysis, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005026
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1411
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005026
    (hemolytic, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005027
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1412
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005027
    (non-hemolytic, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT, disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005038
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1420
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005038
    (denitrification, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1005039
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1421
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1005039
    (nitrogen fixation, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007005
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1423
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007005
    (flagellar arrangement, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007062
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1425
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007062
    (colony morphology, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007070
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1433
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007070
    (pressure tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007072
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1435
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007072
    (radiation tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007073
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1436
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007073
    (osmotic tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007074
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1437
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007074
    (metal tolerance, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007076
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1438
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007076
    (capsule presence, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007077
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1439
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007077
    (biofilm formation capability, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007080
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1440
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007080
    (catalase test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007081
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1441
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007081
    (oxidase test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007082
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1442
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007082
    (urease test, entity_type=CLASS, property_type=None, role=ASSAY_IDENTITY, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007083
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1443
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007083
    (catalase positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007084
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1444
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007084
    (catalase negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007085
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1445
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007085
    (oxidase positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007086
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1446
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007086
    (oxidase negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007087
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1447
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007087
    (urease positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007088
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1448
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007088
    (urease negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007089
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1449
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007089
    (coagulase activity, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007090
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1450
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007090
    (coagulase positive, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007091
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1451
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007091
    (coagulase negative, entity_type=CLASS, property_type=None, role=OUTCOME_CONCEPT,
    disposition=CONTEXT_ONLY).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-1007092
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1452
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:1007092
    (xerophilic phenotype, entity_type=CLASS, property_type=None, role=MEASURES_PHENOTYPE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000002
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1457
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000002
    (assimilates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000003
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1458
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000003
    (builds acid from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000004
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1459
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000004
    (builds base from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000005
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1460
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000005
    (builds gas from, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000006
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1461
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000006
    (uses as carbon source, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000007
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1462
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000007
    (degrades, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000008
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1463
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000008
    (uses as electron acceptor, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000009
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1464
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000009
    (uses as electron donor, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000010
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1465
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000010
    (uses as energy source, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000011
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1466
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000011
    (ferments, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000012
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1467
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000012
    (uses for growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000013
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1468
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000013
    (hydrolyzes, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000014
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1469
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000014
    (uses as nitrogen source, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000016
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1471
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000016
    (oxidizes, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000017
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1472
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000017
    (reduces, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000018
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1473
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000018
    (requires for growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000019
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1474
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000019
    (uses for respiration, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000020
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1475
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000020
    (uses as sulfur source, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000043
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1498
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000043
    (uses for aerobic growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000049
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1504
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000049
    (uses for anaerobic growth, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000051
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1506
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000051
    (uses for anaerobic growth with light, entity_type=PROPERTY, property_type=OBJECT,
    role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000064
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1513
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000064
    (tolerates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000065
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1514
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000065
    (does not tolerate, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000200
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1520
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000200
    (disproportionates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000202
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1522
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000202
    (produces, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000210
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1530
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000210
    (accumulates, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000302
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1561
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000302
    (shows activity of, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000517
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1579
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000517
    (grows in, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE, disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: metpo-METPO-2000601
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1581
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Pinned METPO commit 800c9d27913158efdf466edf2cd710dbf1ce893f verifies METPO:2000601
    (denitrifies, entity_type=PROPERTY, property_type=OBJECT, role=TESTS_PREDICATE,
    disposition=SEEDED).
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: native-gate-c6a4d40
  kind: validation
  reference: just check
  locator: ruff + assaymech validate + assaymech.seed_audit + pytest -q
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: 'Full native gate passed at commit c6a4d40 (exit 0): ruff passed, assaymech
    validate passed 197 records, seed_audit returned records=197, metpo_role_rows=104,
    sources=171, cmm_links=4, and pytest passed 300 tests (3 skipped).'
- evidence_id: vendored-and-template-gates-c6a4d40
  kind: validation
  reference: just check-vendored; just check-template
  locator: scripts/.vendored_canon_ref; workflow/mech-template.json
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: All 22 governed artifacts matched the pinned claw revision (exit 0), and
    template/workflow profile checks returned status=current and Workflow profile
    valid (exit 0).
- evidence_id: site-build-check-c6a4d40
  kind: validation
  reference: just build-site; just check-site
  locator: build/site/
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Static catalogue built cleanly from commit c6a4d40 and passed check-site
    (197 records, 198 pages, valid bound hashes and local links).
- evidence_id: rights-and-history-audit-c6a4d40
  kind: record_content
  reference: LICENSE-DATA; curation/source-catalogue.json; history/records/; README.md;
    docs/seed-provenance.md
  locator: 49 Wave 3 XML sources (48 CC-BY-4.0, 1 CC-BY-3.0); 93 Wave 3 history sidecars;
    197 total records
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: All 49 raw Wave 3 XML <permissions> blocks matched recorded SPDX licenses
    (48 CC-BY-4.0, 1 CC-BY-3.0 on PMC3866512), all 171 catalogue projection_sha256
    digests matched on-disk projections with zero stale/orphan facts, all 41 remediated
    records retained append-only CREATE+EDIT sidecars (38 CREATE+EDIT, 3 CREATE+EDIT+EDIT
    after re-review polish; 8 untouched clean records retained CREATE; 93/93 sidecars
    verified), all 148 prior records and prior review bundles remained untouched,
    and README.md and docs/seed-provenance.md match exact corpus counts.
- evidence_id: wave3-remediation-rereview
  kind: record_content
  reference: Independent adversarial review (3 batch reviewers) + independent remediation
    re-reviewer
  locator: 49 Wave 3 assay records; 0 Blockers; 19 Major fixes; 66 Minor checks; 0
    duplicates across 197 records
  accessed_at: '2026-12-10T17:02:48Z'
  support: supports
  summary: Independent re-reviewer verified 0 Blockers, 20/20 Major fixes (19 initial
    + 1 cross-cutting MAJ-B1, plus 2 re-review-caught measurement.evidence follow-ups
    and 1 cosmetic deduplication), 66/66 Minor checks, 0/171 projection SHA mismatches,
    0/104 METPO symmetry mismatches, 0/93 Wave 3 history sidecar mismatches, 0 remaining
    sub-field locator omissions across all 49 Wave 3 records, and final PASS verdict
    with 0 residual defects.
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000429
  area: grounding
  topic: GC low (METPO:1000429) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1000429
  evidence_ids:
  - metpo-METPO-1000429
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000430
  area: grounding
  topic: GC mid1 (METPO:1000430) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1000430
  evidence_ids:
  - metpo-METPO-1000430
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000431
  area: grounding
  topic: GC mid2 (METPO:1000431) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1000431
  evidence_ids:
  - metpo-METPO-1000431
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000432
  area: grounding
  topic: GC high (METPO:1000432) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1000432
  evidence_ids:
  - metpo-METPO-1000432
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000698
  area: grounding
  topic: gram positive (METPO:1000698) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1000698
  evidence_ids:
  - metpo-METPO-1000698
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000699
  area: grounding
  topic: gram negative (METPO:1000699) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1000699
  evidence_ids:
  - metpo-METPO-1000699
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000700
  area: grounding
  topic: gram variable (METPO:1000700) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1000700
  evidence_ids:
  - metpo-METPO-1000700
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000702
  area: grounding
  topic: motile (METPO:1000702) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1000702
  evidence_ids:
  - metpo-METPO-1000702
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000703
  area: grounding
  topic: non motile (METPO:1000703) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1000703
  evidence_ids:
  - metpo-METPO-1000703
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000805
  area: grounding
  topic: Electron transfer (METPO:1000805) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000805
  evidence_ids:
  - metpo-METPO-1000805
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000844
  area: grounding
  topic: Methanogenesis (METPO:1000844) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000844
  evidence_ids:
  - metpo-METPO-1000844
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000845
  area: grounding
  topic: Acetogenesis (METPO:1000845) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1000845
  evidence_ids:
  - metpo-METPO-1000845
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000871
  area: grounding
  topic: spore forming (METPO:1000871) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1000871
  evidence_ids:
  - metpo-METPO-1000871
  - wave3-remediation-rereview
- assessment_id: role-METPO-1000872
  area: grounding
  topic: non-spore forming (METPO:1000872) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1000872
  evidence_ids:
  - metpo-METPO-1000872
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1002005
  area: grounding
  topic: Fermentation (METPO:1002005) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1002005
  evidence_ids:
  - metpo-METPO-1002005
  - wave3-remediation-rereview
- assessment_id: role-METPO-1002006
  area: grounding
  topic: Syntrophy (METPO:1002006) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1002006
  evidence_ids:
  - metpo-METPO-1002006
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1004000
  area: grounding
  topic: pathogenic to host (METPO:1004000) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 1 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1004000
  evidence_ids:
  - metpo-METPO-1004000
  - wave3-remediation-rereview
- assessment_id: role-METPO-1004002
  area: grounding
  topic: animal pathogen (METPO:1004002) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1004002
  evidence_ids:
  - metpo-METPO-1004002
  - wave3-remediation-rereview
- assessment_id: role-METPO-1004003
  area: grounding
  topic: plant pathogen (METPO:1004003) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1004003
  evidence_ids:
  - metpo-METPO-1004003
  - wave3-remediation-rereview
- assessment_id: role-METPO-1004004
  area: grounding
  topic: human pathogen (METPO:1004004) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1004004
  evidence_ids:
  - metpo-METPO-1004004
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1005011
  area: grounding
  topic: indole test positive (METPO:1005011) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1005011
  evidence_ids:
  - metpo-METPO-1005011
  - wave3-remediation-rereview
- assessment_id: role-METPO-1005012
  area: grounding
  topic: indole test negative (METPO:1005012) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1005012
  evidence_ids:
  - metpo-METPO-1005012
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1005014
  area: grounding
  topic: methyl red test positive (METPO:1005014) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1005014
  evidence_ids:
  - metpo-METPO-1005014
  - wave3-remediation-rereview
- assessment_id: role-METPO-1005015
  area: grounding
  topic: methyl red test negative (METPO:1005015) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1005015
  evidence_ids:
  - metpo-METPO-1005015
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1005017
  area: grounding
  topic: Voges-Proskauer test positive (METPO:1005017) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1005017
  evidence_ids:
  - metpo-METPO-1005017
  - wave3-remediation-rereview
- assessment_id: role-METPO-1005018
  area: grounding
  topic: Voges-Proskauer test negative (METPO:1005018) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1005018
  evidence_ids:
  - metpo-METPO-1005018
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1005026
  area: grounding
  topic: hemolytic (METPO:1005026) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1005026
  evidence_ids:
  - metpo-METPO-1005026
  - wave3-remediation-rereview
- assessment_id: role-METPO-1005027
  area: grounding
  topic: non-hemolytic (METPO:1005027) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1005027
  evidence_ids:
  - metpo-METPO-1005027
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1007072
  area: grounding
  topic: radiation tolerance (METPO:1007072) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007072
  evidence_ids:
  - metpo-METPO-1007072
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1007077
  area: grounding
  topic: biofilm formation capability (METPO:1007077) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 4 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007077
  evidence_ids:
  - metpo-METPO-1007077
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-1007083
  area: grounding
  topic: catalase positive (METPO:1007083) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1007083
  evidence_ids:
  - metpo-METPO-1007083
  - wave3-remediation-rereview
- assessment_id: role-METPO-1007084
  area: grounding
  topic: catalase negative (METPO:1007084) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1007084
  evidence_ids:
  - metpo-METPO-1007084
  - wave3-remediation-rereview
- assessment_id: role-METPO-1007085
  area: grounding
  topic: oxidase positive (METPO:1007085) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1007085
  evidence_ids:
  - metpo-METPO-1007085
  - wave3-remediation-rereview
- assessment_id: role-METPO-1007086
  area: grounding
  topic: oxidase negative (METPO:1007086) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1007086
  evidence_ids:
  - metpo-METPO-1007086
  - wave3-remediation-rereview
- assessment_id: role-METPO-1007087
  area: grounding
  topic: urease positive (METPO:1007087) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1007087
  evidence_ids:
  - metpo-METPO-1007087
  - wave3-remediation-rereview
- assessment_id: role-METPO-1007088
  area: grounding
  topic: urease negative (METPO:1007088) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1007088
  evidence_ids:
  - metpo-METPO-1007088
  - wave3-remediation-rereview
- assessment_id: role-METPO-1007089
  area: grounding
  topic: coagulase activity (METPO:1007089) selection role
  outcome: supported
  summary: Verified METPO class grounded via MEASURES_PHENOTYPE to 2 operational assay(s)
    with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:1007089
  evidence_ids:
  - metpo-METPO-1007089
  - wave3-remediation-rereview
- assessment_id: role-METPO-1007090
  area: grounding
  topic: coagulase positive (METPO:1007090) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1007090
  evidence_ids:
  - metpo-METPO-1007090
  - wave3-remediation-rereview
- assessment_id: role-METPO-1007091
  area: grounding
  topic: coagulase negative (METPO:1007091) selection role
  outcome: supported
  summary: Verified outcome class retained strictly as CONTEXT_ONLY with empty seed_ids
    and zero record citations across all 197 records.
  target_ids:
  - selection:METPO:1007091
  evidence_ids:
  - metpo-METPO-1007091
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000006
  area: grounding
  topic: uses as carbon source (METPO:2000006) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 4 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000006
  evidence_ids:
  - metpo-METPO-2000006
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000008
  area: grounding
  topic: uses as electron acceptor (METPO:2000008) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 3 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000008
  evidence_ids:
  - metpo-METPO-2000008
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000009
  area: grounding
  topic: uses as electron donor (METPO:2000009) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 5 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000009
  evidence_ids:
  - metpo-METPO-2000009
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000013
  area: grounding
  topic: hydrolyzes (METPO:2000013) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 25 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000013
  evidence_ids:
  - metpo-METPO-2000013
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000016
  area: grounding
  topic: oxidizes (METPO:2000016) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 11 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000016
  evidence_ids:
  - metpo-METPO-2000016
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000017
  area: grounding
  topic: reduces (METPO:2000017) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 8 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000017
  evidence_ids:
  - metpo-METPO-2000017
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000020
  area: grounding
  topic: uses as sulfur source (METPO:2000020) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000020
  evidence_ids:
  - metpo-METPO-2000020
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000043
  area: grounding
  topic: uses for aerobic growth (METPO:2000043) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000043
  evidence_ids:
  - metpo-METPO-2000043
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000051
  area: grounding
  topic: uses for anaerobic growth with light (METPO:2000051) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 1 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000051
  evidence_ids:
  - metpo-METPO-2000051
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000064
  area: grounding
  topic: tolerates (METPO:2000064) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 18 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000064
  evidence_ids:
  - metpo-METPO-2000064
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000065
  area: grounding
  topic: does not tolerate (METPO:2000065) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 18 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000065
  evidence_ids:
  - metpo-METPO-2000065
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000202
  area: grounding
  topic: produces (METPO:2000202) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 27 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000202
  evidence_ids:
  - metpo-METPO-2000202
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000210
  area: grounding
  topic: accumulates (METPO:2000210) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 5 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000210
  evidence_ids:
  - metpo-METPO-2000210
  - wave3-remediation-rereview
- assessment_id: role-METPO-2000302
  area: grounding
  topic: shows activity of (METPO:2000302) selection role
  outcome: supported
  summary: Verified METPO OBJECT property grounded via TESTS_PREDICATE to 31 operational
    assay(s) with symmetric seed_ids enforcement.
  target_ids:
  - selection:METPO:2000302
  evidence_ids:
  - metpo-METPO-2000302
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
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
  - wave3-remediation-rereview
- assessment_id: assay-agar-dilution-mic-assay
  area: evidence
  topic: CLSI agar dilution minimum inhibitory concentration (MIC) assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-5, xml:#s4-10, xml:#s4-12-1)
    and pinned METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)):
    operational method, measurement readout (unit ''μg/mL''), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:agar-dilution-mic-assay
  evidence_ids:
  - src-mann-2026-pmc13825964
  - metpo-METPO-2000064
  - metpo-METPO-2000065
  - wave3-remediation-rereview
- assessment_id: assay-ames-salmonella-reverse-mutation-assay
  area: evidence
  topic: Ames Salmonella typhimurium histidine reverse mutation pre-incubation plate
    assay (OECD 471) scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec1-10915818231215692,
    xml:#sec10-10915818231215692, xml:#sec4-10915818231215692) and pinned METPO (explicit
    metpo research gap): operational method, measurement readout (unit ''revertant
    colonies/plate''), 2 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:ames-salmonella-reverse-mutation-assay
  evidence_ids:
  - src-baran-2023-pmc10916352
  - wave3-remediation-rereview
- assessment_id: assay-anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay
  area: evidence
  topic: Anaerobic stationary-phase hydrogenogenic CO oxidation headspace GC-TCD assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec13, xml:#sec15, xml:#sec16,
    xml:#sec5, xml:#sec8) and pinned METPO (METPO:2000016 (TESTS_PREDICATE), METPO:2000202
    (TESTS_PREDICATE)): operational method, measurement readout (unit ''mmol''), 3
    sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay
  evidence_ids:
  - src-katayama-2026-pmc13077300
  - metpo-METPO-2000016
  - metpo-METPO-2000202
  - wave3-remediation-rereview
- assessment_id: assay-anammox-15n-isotope-pairing-gc-irms-assay
  area: evidence
  topic: 15N isotope-pairing Exetainer GC/IRMS anaerobic ammonium oxidation (anammox)
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2c, xml:#s2d, xml:#s3c1,
    xml:#s3d1, xml:#s4a) and pinned METPO (METPO:2000016 (TESTS_PREDICATE), METPO:2000017
    (TESTS_PREDICATE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement
    readout (unit ''nmol N L^-1 d^-1''), 3 sourced control block(s), explicit cmmmech
    gap, source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  evidence_ids:
  - src-kalvelage-2011-pmc3247244
  - metpo-METPO-2000016
  - metpo-METPO-2000017
  - metpo-METPO-2000202
  - wave3-remediation-rereview
- assessment_id: assay-antifungal-broth-microdilution-mic-assay
  area: evidence
  topic: Modified CLSI M27-A4 yeast-phase antifungal broth microdilution MIC assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-3, xml:#s2-4, xml:#s2-5,
    xml:#s2-6, xml:#s3-1, xml:#s3-2, xml:#s4) and pinned METPO (METPO:2000064 (TESTS_PREDICATE),
    METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''μg/mL''), 2 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:antifungal-broth-microdilution-mic-assay
  evidence_ids:
  - src-pan-2026-pmc13712858
  - metpo-METPO-2000064
  - metpo-METPO-2000065
  - wave3-remediation-rereview
- assessment_id: assay-aspergillus-cell-free-4-mug-beta-glucuronidase-assay
  area: evidence
  topic: Fungal cell-free extract 4-MUG fluorometric beta-glucuronidase (GUS) reporter
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec11, xml:#Sec12, xml:#Sec15,
    xml:#Sec3, xml:#Sec4) and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000013
    (TESTS_PREDICATE)): operational method, measurement readout (unit omitted (qualitative
    or multi-metric/unresolved source unit)), 1 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay
  evidence_ids:
  - src-yan-2022-pmc9047365
  - metpo-METPO-2000302
  - metpo-METPO-2000013
  - wave3-remediation-rereview
- assessment_id: assay-bioelectrochemical-chronoamperometry-eet-assay
  area: evidence
  topic: Three-electrode bioelectrochemical chronoamperometry and turnover cyclic
    voltammetry extracellular electron transfer (EET) assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2.1, xml:#sec2.2,
    xml:#sec2.3, xml:#sec2.4, xml:#sec2.5, xml:#sec2.6, xml:#sec3.1, xml:#sec3.2,
    xml:#sec4) and pinned METPO (METPO:1000805 (MEASURES_PHENOTYPE), METPO:2000009
    (TESTS_PREDICATE), METPO:2000008 (TESTS_PREDICATE)): operational method, measurement
    readout (unit ''mA''), 3 sourced control block(s), explicit cmmmech gap, source
    license, and study limitations match primary source bytes post-remediation with
    zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:bioelectrochemical-chronoamperometry-eet-assay
  evidence_ids:
  - src-miller-2026-pmc13786953
  - metpo-METPO-1000805
  - metpo-METPO-2000009
  - metpo-METPO-2000008
  - wave3-remediation-rereview
- assessment_id: assay-biofilm-persister-biphasic-time-kill-assay
  area: evidence
  topic: Biofilm-associated antibiotic persister biphasic time-kill CFU assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-6, xml:#s2-7, xml:#s3-6,
    xml:#s4-10, xml:#s4-9) and pinned METPO (explicit metpo research gap): operational
    method, measurement readout (unit ''CFU/mL''), 1 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:biofilm-persister-biphasic-time-kill-assay
  evidence_ids:
  - src-sobol-2026-pmc13436075
  - wave3-remediation-rereview
- assessment_id: assay-calcofluor-white-fungal-cell-wall-stain-assay
  area: evidence
  topic: Calcofluor White fluorescence microscopy fungal cell wall integrity stain
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec11, xml:#Sec17, xml:#Sec20,
    xml:#Sec22, xml:#Sec3, xml:#Sec5) and pinned METPO (explicit metpo research gap):
    operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:calcofluor-white-fungal-cell-wall-stain-assay
  evidence_ids:
  - src-souza-2026-pmc13687208
  - wave3-remediation-rereview
- assessment_id: assay-carba-np-colorimetric-carbapenemase-assay
  area: evidence
  topic: CarbAcineto NP rapid colorimetric imipenem-hydrolysis carbapenemase assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec12, xml:#Sec13, xml:#Sec14,
    xml:#Sec3, xml:#Sec5, xml:#Sec8) and pinned METPO (METPO:2000302 (TESTS_PREDICATE),
    METPO:2000013 (TESTS_PREDICATE)): operational method, measurement readout (unit
    omitted (qualitative or multi-metric/unresolved source unit)), 1 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:carba-np-colorimetric-carbapenemase-assay
  evidence_ids:
  - src-abouelfetouh-2019-pmc6868752
  - metpo-METPO-2000302
  - metpo-METPO-2000013
  - wave3-remediation-rereview
- assessment_id: assay-cefoxitin-disk-diffusion-mrsa-screen-assay
  area: evidence
  topic: Cefoxitin 30 ug disc diffusion MRSA susceptibility screening assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec15, xml:#Sec16, xml:#Sec3,
    xml:#Sec4, xml:#Sec5, xml:#Sec6, xml:#Sec8) and pinned METPO (METPO:2000064 (TESTS_PREDICATE),
    METPO:2000065 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''mm''), explicit controls research gap, explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay
  evidence_ids:
  - src-azzam-2023-pmc10920565
  - metpo-METPO-2000064
  - metpo-METPO-2000065
  - wave3-remediation-rereview
- assessment_id: assay-chemostat-steady-state-exopolymer-yield-assay
  area: evidence
  topic: Stirred-tank chemostat steady-state biomass, substrate consumption, and exopolymer
    yield assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2dot1-microorganisms-08-01935,
    xml:#sec2dot2-microorganisms-08-01935, xml:#sec2dot3-microorganisms-08-01935,
    xml:#sec3dot1-microorganisms-08-01935, xml:#sec4-microorganisms-08-01935) and
    pinned METPO (METPO:2000202 (TESTS_PREDICATE)): operational method, measurement
    readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2
    sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:chemostat-steady-state-exopolymer-yield-assay
  evidence_ids:
  - src-radchenkova-2020-pmc7762148
  - metpo-METPO-2000202
  - wave3-remediation-rereview
- assessment_id: assay-chromate-reduction-diphenylcarbazide-assay
  area: evidence
  topic: 1,5-Diphenylcarbazide (DPC) colorimetric hexavalent chromium [Cr(VI)] reduction
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2.1, xml:#sec2.3,
    xml:#sec2.4, xml:#sec2.5, xml:#sec2.9, xml:#sec3.1, xml:#sec3.2, xml:#sec3.3,
    xml:#sec3.5, xml:#sec3.6, xml:#sec3.7, xml:#sec3.8, xml:#sec4) and pinned METPO
    (METPO:2000017 (TESTS_PREDICATE)): operational method, measurement readout (unit
    ''%''), 1 sourced control block(s), explicit cmmmech gap, source license, and
    study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:chromate-reduction-diphenylcarbazide-assay
  evidence_ids:
  - src-ram-talib-2019-pmc6556361
  - metpo-METPO-2000017
  - wave3-remediation-rereview
- assessment_id: assay-clsm-live-dead-biofilm-3d-architecture-assay
  area: evidence
  topic: Confocal laser scanning microscopy (CLSM) SYTO 9/PI 3D biofilm architecture
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s0002-s2001, xml:#s0002-s2002,
    xml:#s0002-s2007, xml:#s0002-s2008, xml:#s0003-s2002, xml:#s0004) and pinned METPO
    (METPO:1007077 (MEASURES_PHENOTYPE)): operational method, measurement readout
    (unit omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced
    control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:clsm-live-dead-biofilm-3d-architecture-assay
  evidence_ids:
  - src-yang-2025-pmc12269051
  - metpo-METPO-1007077
  - wave3-remediation-rereview
- assessment_id: assay-coaggregation-spectrophotometric-assay
  area: evidence
  topic: Spectrophotometric bacterial co-aggregation sedimentation assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2dot1-microorganisms-10-02515,
    xml:#sec2dot2-microorganisms-10-02515, xml:#sec2dot2dot2-microorganisms-10-02515,
    xml:#sec2dot2dot3-microorganisms-10-02515, xml:#sec2dot8-microorganisms-10-02515,
    xml:#sec3dot1dot2-microorganisms-10-02515, xml:#sec3dot1dot3-microorganisms-10-02515,
    xml:#sec4-microorganisms-10-02515) and pinned METPO (explicit metpo research gap):
    operational method, measurement readout (unit ''%''), explicit controls research
    gap, explicit cmmmech gap, source license, and study limitations match primary
    source bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:coaggregation-spectrophotometric-assay
  evidence_ids:
  - src-wang-2022-pmc9788042
  - wave3-remediation-rereview
- assessment_id: assay-cobalt60-gamma-radiation-cfu-survival-assay
  area: evidence
  topic: Cobalt-60 gamma ionizing radiation CFU survival and D10 assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec15, xml:#Sec17, xml:#Sec3,
    xml:#Sec6, xml:#Sec7) and pinned METPO (METPO:1007072 (MEASURES_PHENOTYPE)): operational
    method, measurement readout (unit ''Gy''), 2 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:cobalt60-gamma-radiation-cfu-survival-assay
  evidence_ids:
  - src-hennessa-2025-pmc12507995
  - metpo-METPO-1007072
  - wave3-remediation-rereview
- assessment_id: assay-d-zone-inducible-clindamycin-resistance-assay
  area: evidence
  topic: Erythromycin-clindamycin D-zone inducible clindamycin resistance disk diffusion
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#S0002, xml:#S0003, xml:#S0004,
    xml:#S0005, xml:#S0006, xml:#S0007, xml:#S0012, xml:#S0013, xml:#S0016) and pinned
    METPO (METPO:2000064 (TESTS_PREDICATE), METPO:2000065 (TESTS_PREDICATE)): operational
    method, measurement readout (unit omitted (qualitative or multi-metric/unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:d-zone-inducible-clindamycin-resistance-assay
  evidence_ids:
  - src-timsina-2020-pmc7787115
  - metpo-METPO-2000064
  - metpo-METPO-2000065
  - wave3-remediation-rereview
- assessment_id: assay-dual-boncat-click-translational-activity-assay
  area: evidence
  topic: Bio-orthogonal non-canonical amino acid tagging (dual-BONCAT) click-chemistry
    translational activity assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-2, xml:#s2-3,
    xml:#s2-4, xml:#s2-5, xml:#s3-1, xml:#s3-2, xml:#s3-3, xml:#s3-3-1, xml:#s3-3-2,
    xml:#s3-3-3, xml:#s3-4, xml:#s3-5, xml:#s3-6-1, xml:#s3-6-2) and pinned METPO
    (explicit metpo research gap): operational method, measurement readout (unit omitted
    (qualitative or multi-metric/unresolved source unit)), 2 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:dual-boncat-click-translational-activity-assay
  evidence_ids:
  - src-mankel-2026-pmc13188899
  - wave3-remediation-rereview
- assessment_id: assay-dual-culture-antifungal-antagonism-plate-assay
  area: evidence
  topic: Four-point dual-culture plate confrontation antifungal antagonism assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2dot2-microorganisms-14-00758,
    xml:#sec2dot5-microorganisms-14-00758, xml:#sec2dot9-microorganisms-14-00758,
    xml:#sec3dot1-microorganisms-14-00758, xml:#sec3dot3-microorganisms-14-00758)
    and pinned METPO (explicit metpo research gap): operational method, measurement
    readout (unit ''%''), 1 sourced control block(s), explicit cmmmech gap, source
    license, and study limitations match primary source bytes post-remediation with
    zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:dual-culture-antifungal-antagonism-plate-assay
  evidence_ids:
  - src-ji-2026-pmc13119494
  - wave3-remediation-rereview
- assessment_id: assay-elastin-congo-red-elastase-assay
  area: evidence
  topic: Elastin-Congo red (ECR) spectrophotometric elastase activity assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec2-2, xml:#sec2-7-1,
    xml:#sec2-7-2, xml:#sec3-4, xml:#sec3-7) and pinned METPO (METPO:2000013 (TESTS_PREDICATE),
    METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit
    omitted (qualitative or multi-metric/unresolved source unit)), 1 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:elastin-congo-red-elastase-assay
  evidence_ids:
  - src-khatun-2023-pmc10536470
  - metpo-METPO-2000013
  - metpo-METPO-2000302
  - wave3-remediation-rereview
- assessment_id: assay-epithelial-cell-adhesion-cfu-assay
  area: evidence
  topic: Caco-2 intestinal epithelial cell bacterial adhesion Triton X-100 lysis CFU
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-3, xml:#s4-1, xml:#s4-13,
    xml:#s4-3, xml:#s4-9) and pinned METPO (explicit metpo research gap): operational
    method, measurement readout (unit ''%''), 1 sourced control block(s), explicit
    cmmmech gap, source license, and study limitations match primary source bytes
    post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:epithelial-cell-adhesion-cfu-assay
  evidence_ids:
  - src-an-2026-pmc13729200
  - wave3-remediation-rereview
- assessment_id: assay-fibrin-plate-fibrinolytic-assay
  area: evidence
  topic: Thrombin-clotted bovine fibrin-agarose plate fibrinolytic clearing assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec11, xml:#Sec13, xml:#Sec15,
    xml:#Sec17, xml:#Sec18, xml:#Sec21, xml:#Sec6) and pinned METPO (METPO:2000013
    (TESTS_PREDICATE), METPO:2000302 (TESTS_PREDICATE)): operational method, measurement
    readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2
    sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:fibrin-plate-fibrinolytic-assay
  evidence_ids:
  - src-yan-2021-pmc8353737
  - metpo-METPO-2000013
  - metpo-METPO-2000302
  - wave3-remediation-rereview
- assessment_id: assay-galleria-mellonella-larvae-virulence-survival-assay
  area: evidence
  topic: Galleria mellonella larva hemocoel injection Kaplan-Meier virulence survival
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-6, xml:#s3-2,
    xml:#s4) and pinned METPO (METPO:1004000 (MEASURES_PHENOTYPE)): operational method,
    measurement readout (unit omitted (qualitative or multi-metric/unresolved source
    unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and
    study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:galleria-mellonella-larvae-virulence-survival-assay
  evidence_ids:
  - src-lutz-2026-pmc13436325
  - metpo-METPO-1004000
  - wave3-remediation-rereview
- assessment_id: assay-h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay
  area: evidence
  topic: Pressurized H2/CO2 and CO/CO2 anaerobic serum-bottle acetogenesis HPLC-RID
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec13, xml:#Sec14, xml:#Sec3,
    xml:#Sec7, xml:#Sec8) and pinned METPO (METPO:1000845 (MEASURES_PHENOTYPE), METPO:2000202
    (TESTS_PREDICATE)): operational method, measurement readout (unit ''g/l''), 2
    sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay
  evidence_ids:
  - src-munir-2026-pmc12852162
  - metpo-METPO-1000845
  - metpo-METPO-2000202
  - wave3-remediation-rereview
- assessment_id: assay-hcr-fish-epifluorescence-cell-enumeration-assay
  area: evidence
  topic: Hybridization chain reaction fluorescence in situ hybridization (HCR-FISH)
    epifluorescence microbial detection and enumeration assay scientific and provenance
    fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec10, xml:#Sec14, xml:#Sec15,
    xml:#Sec16, xml:#Sec17, xml:#Sec18, xml:#Sec19, xml:#Sec20, xml:#Sec4, xml:#Sec5,
    xml:#Sec7, xml:#Sec8, xml:#Sec9) and pinned METPO (explicit metpo research gap):
    operational method, measurement readout (unit ''cells/ml''), 3 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay
  evidence_ids:
  - src-jia-2021-pmc10077247
  - wave3-remediation-rereview
- assessment_id: assay-hoechst-33342-polyphosphate-fluorometric-assay
  area: evidence
  topic: Hoechst 33342 (NucBlue) 96-well fluorometric intracellular polyphosphate
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-18, xml:#s2-23,
    xml:#s2-24, xml:#s3-5, xml:#s3-6) and pinned METPO (METPO:2000210 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved
    source unit)), 2 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:hoechst-33342-polyphosphate-fluorometric-assay
  evidence_ids:
  - src-salpadoru-2025-pmc12632274
  - metpo-METPO-2000210
  - wave3-remediation-rereview
- assessment_id: assay-luria-delbruck-fluctuation-mutation-rate-assay
  area: evidence
  topic: Luria-Delbrück fluctuation spontaneous mutation rate and mutant-screening
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec003, xml:#sec006,
    xml:#sec011, xml:#sec013, xml:#sec021, xml:#sec023) and pinned METPO (explicit
    metpo research gap): operational method, measurement readout (unit ''per cell
    per division''), explicit controls research gap, explicit cmmmech gap, source
    license, and study limitations match primary source bytes post-remediation with
    zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:luria-delbruck-fluctuation-mutation-rate-assay
  evidence_ids:
  - src-hughes-2025-pmc12186936
  - wave3-remediation-rereview
- assessment_id: assay-manganese-lignin-peroxidase-spectrophotometric-assay
  area: evidence
  topic: Crude-supernatant manganese peroxidase (2,6-DMP) and lignin peroxidase (veratryl
    alcohol) spectrophotometric assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-5, xml:#s3-1, xml:#s3-7)
    and pinned METPO (METPO:2000302 (TESTS_PREDICATE), METPO:2000016 (TESTS_PREDICATE)):
    operational method, measurement readout (unit ''U L^-1''), 1 sourced control block(s),
    explicit cmmmech gap, source license, and study limitations match primary source
    bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay
  evidence_ids:
  - src-ley-2023-pmc10269927
  - metpo-METPO-2000302
  - metpo-METPO-2000016
  - wave3-remediation-rereview
- assessment_id: assay-manganese-oxidation-leucoberbelin-blue-assay
  area: evidence
  topic: Leucoberbelin blue (LBB) colorimetric Mn(II) oxidation assay scientific and
    provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-3, xml:#s2-5,
    xml:#s3-2, xml:#s3-4, xml:#s3-5) and pinned METPO (METPO:2000016 (TESTS_PREDICATE),
    METPO:2000302 (TESTS_PREDICATE)): operational method, measurement readout (unit
    omitted (qualitative or multi-metric/unresolved source unit)), 2 sourced control
    block(s), explicit cmmmech gap, source license, and study limitations match primary
    source bytes post-remediation with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:manganese-oxidation-leucoberbelin-blue-assay
  evidence_ids:
  - src-xu-2024-pmc11708043
  - metpo-METPO-2000016
  - metpo-METPO-2000302
  - wave3-remediation-rereview
- assessment_id: assay-methylotrophic-methanol-sole-carbon-growth-assay
  area: evidence
  topic: Methylotrophic yeast buffered minimal methanol growth-kinetics and HPLC-RI
    substrate-consumption assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec14, xml:#Sec15, xml:#Sec16,
    xml:#Sec17, xml:#Sec18, xml:#Sec4, xml:#Sec5, xml:#Sec6, xml:#Sec7, xml:#Sec8)
    and pinned METPO (METPO:2000006 (TESTS_PREDICATE)): operational method, measurement
    readout (unit ''h^-1''), 1 sourced control block(s), explicit cmmmech gap, source
    license, and study limitations match primary source bytes post-remediation with
    zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:methylotrophic-methanol-sole-carbon-growth-assay
  evidence_ids:
  - src-avila-cabre-2023-pmc10655335
  - metpo-METPO-2000006
  - wave3-remediation-rereview
- assessment_id: assay-microaerobic-iron-oxidation-gradient-tube-assay
  area: evidence
  topic: FeS-plug semi-solid gradient-tube microaerobic Fe(II) oxidation MPN assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2, xml:#s3, xml:#s4)
    and pinned METPO (METPO:2000016 (TESTS_PREDICATE)): operational method, measurement
    readout (unit ''cells per g wet wt''), 1 sourced control block(s), explicit cmmmech
    gap, source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:microaerobic-iron-oxidation-gradient-tube-assay
  evidence_ids:
  - src-fabisch-2013-pmc3866512
  - metpo-METPO-2000016
  - wave3-remediation-rereview
- assessment_id: assay-mitomycin-c-prophage-induction-plaque-assay
  area: evidence
  topic: Mitomycin C SOS prophage induction and double-layer indicator plaque assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s003, xml:#s006, xml:#s012,
    xml:#s013, xml:#s016, xml:#s017) and pinned METPO (explicit metpo research gap):
    operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:mitomycin-c-prophage-induction-plaque-assay
  evidence_ids:
  - src-cherbuin-2025-pmc12929009
  - wave3-remediation-rereview
- assessment_id: assay-nile-red-pha-granule-fluorescence-assay
  area: evidence
  topic: Nile red whole-cell microplate fluorometric polyhydroxyalkanoate (PHA) granule
    screening assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec005, xml:#sec007,
    xml:#sec019, xml:#sec020, xml:#sec021, xml:#sec022) and pinned METPO (METPO:2000210
    (TESTS_PREDICATE)): operational method, measurement readout (unit ''RFU''), 2
    sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:nile-red-pha-granule-fluorescence-assay
  evidence_ids:
  - src-tenkanen-2026-pmc13020758
  - metpo-METPO-2000210
  - wave3-remediation-rereview
- assessment_id: assay-pairwise-relative-fitness-competition-assay
  area: evidence
  topic: Pairwise serial-transfer solid-agar competitive relative fitness (Malthusian-parameter)
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec015, xml:#sec016,
    xml:#sec022, xml:#sec036, xml:#sec037) and pinned METPO (explicit metpo research
    gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved
    source unit)), 2 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:pairwise-relative-fitness-competition-assay
  evidence_ids:
  - src-wirachman-2024-pmc11658703
  - wave3-remediation-rereview
- assessment_id: assay-peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay
  area: evidence
  topic: Cell-wall peptidoglycan acid-hydrolysis TLC diamino-acid chemotaxonomy assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec4, xml:#Sec6, xml:#Sec7)
    and pinned METPO (explicit metpo research gap): operational method, measurement
    readout (unit omitted (qualitative or multi-metric/unresolved source unit)), explicit
    controls research gap, explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay
  evidence_ids:
  - src-zhuo-2019-pmc7033078
  - wave3-remediation-rereview
- assessment_id: assay-phage-spot-host-range-eop-assay
  area: evidence
  topic: Bacteriophage spot-on-the-lawn host-range and efficiency of plating (EOP)
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-5, xml:#s4-1, xml:#s4-2,
    xml:#s4-9) and pinned METPO (explicit metpo research gap): operational method,
    measurement readout (unit omitted (qualitative or multi-metric/unresolved source
    unit)), 1 sourced control block(s), explicit cmmmech gap, source license, and
    study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:phage-spot-host-range-eop-assay
  evidence_ids:
  - src-khan-2026-pmc13340146
  - wave3-remediation-rereview
- assessment_id: assay-phage-transduction-frequency-cfu-pfu-assay
  area: evidence
  topic: Bacteriophage phi11 generalized and comparative transduction frequency assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-2, xml:#s2-3,
    xml:#s2-4, xml:#s4-1, xml:#s4-3, xml:#s4-4, xml:#s4-5, xml:#s4-6) and pinned METPO
    (explicit metpo research gap): operational method, measurement readout (unit ''CFU/PFU''),
    2 sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:phage-transduction-frequency-cfu-pfu-assay
  evidence_ids:
  - src-bowring-2022-pmc8826898
  - wave3-remediation-rereview
- assessment_id: assay-phototrophic-anaerobic-light-aerobic-dark-growth-assay
  area: evidence
  topic: Phototrophic anaerobic-light versus aerobic-dark growth and starvation-survival
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s1, xml:#s2-1, xml:#s2-2,
    xml:#s2-3, xml:#s2-4, xml:#s2-5, xml:#s4-1, xml:#s4-2) and pinned METPO (METPO:2000051
    (TESTS_PREDICATE), METPO:2000043 (TESTS_PREDICATE)): operational method, measurement
    readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 2
    sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay
  evidence_ids:
  - src-fones-2026-pmc13343836
  - metpo-METPO-2000051
  - metpo-METPO-2000043
  - wave3-remediation-rereview
- assessment_id: assay-pma-viability-qpcr-ddpcr-assay
  area: evidence
  topic: Propidium monoazide (PMA) viability qPCR and triplex droplet digital PCR
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec1, xml:#sec10, xml:#sec11,
    xml:#sec14, xml:#sec16, xml:#sec17, xml:#sec18, xml:#sec19, xml:#sec20, xml:#sec3,
    xml:#sec4, xml:#sec6, xml:#sec7, xml:#sec8, xml:#sec9) and pinned METPO (explicit
    metpo research gap): operational method, measurement readout (unit ''CFU/mL''),
    3 sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:pma-viability-qpcr-ddpcr-assay
  evidence_ids:
  - src-yang-2023-pmc10288211
  - wave3-remediation-rereview
- assessment_id: assay-polar-lipid-2d-tlc-chemotaxonomy-assay
  area: evidence
  topic: Two-dimensional thin-layer chromatography (2D-TLC) cellular polar lipid chemotaxonomy
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s10, xml:#s2, xml:#s6,
    xml:#s7, xml:#s9) and pinned METPO (explicit metpo research gap): operational
    method, measurement readout (unit omitted (qualitative or multi-metric/unresolved
    source unit)), 1 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay
  evidence_ids:
  - src-won-2025-pmc12688033
  - wave3-remediation-rereview
- assessment_id: assay-scfa-organic-acid-fermentation-hplc-rid-assay
  area: evidence
  topic: Anaerobic fermentation short-chain fatty acid and organic acid HPLC-RID assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec10, xml:#Sec11, xml:#Sec12,
    xml:#Sec13, xml:#Sec14, xml:#Sec3, xml:#Sec7) and pinned METPO (METPO:1002005
    (MEASURES_PHENOTYPE), METPO:2000202 (TESTS_PREDICATE)): operational method, measurement
    readout (unit ''mmol/gDW''), 2 sourced control block(s), explicit cmmmech gap,
    source license, and study limitations match primary source bytes post-remediation
    with zero unresolved Blocker or Major findings.'
  target_ids:
  - AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay
  evidence_ids:
  - src-gindt-2024-pmc11405475
  - metpo-METPO-1002005
  - metpo-METPO-2000202
  - wave3-remediation-rereview
- assessment_id: assay-slide-coagulase-clumping-factor-assay
  area: evidence
  topic: Slide coagulase (clumping factor / bound coagulase) rabbit-plasma agglutination
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2, xml:#s3) and pinned
    METPO (METPO:1007089 (MEASURES_PHENOTYPE)): operational method, measurement readout
    (unit omitted (qualitative or multi-metric/unresolved source unit)), explicit
    controls research gap, explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:slide-coagulase-clumping-factor-assay
  evidence_ids:
  - src-kummel-2016-pmc5061776
  - metpo-METPO-1007089
  - wave3-remediation-rereview
- assessment_id: assay-sole-sulfur-source-minimal-growth-assay
  area: evidence
  topic: Sole-sulfur-source defined minimal-medium automated growth curve assay scientific
    and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#sec18, xml:#sec23, xml:#sec27,
    xml:#sec6) and pinned METPO (METPO:2000020 (TESTS_PREDICATE)): operational method,
    measurement readout (unit omitted (qualitative or multi-metric/unresolved source
    unit)), 2 sourced control block(s), explicit cmmmech gap, source license, and
    study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:sole-sulfur-source-minimal-growth-assay
  evidence_ids:
  - src-yousfi-2026-pmc13352529
  - metpo-METPO-2000020
  - wave3-remediation-rereview
- assessment_id: assay-split-plate-volatile-antagonism-assay
  area: evidence
  topic: Bicameral split-plate microbial volatile organic compound (VOC) antifungal
    antagonism assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-2, xml:#s2-3, xml:#s4-1,
    xml:#s4-3, xml:#s4-4, xml:#s4-5) and pinned METPO (METPO:2000202 (TESTS_PREDICATE)):
    operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved
    source unit)), 2 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:split-plate-volatile-antagonism-assay
  evidence_ids:
  - src-stulanovic-2025-pmc12542781
  - metpo-METPO-2000202
  - wave3-remediation-rereview
- assessment_id: assay-syntrophic-propionate-methanogenesis-coculture-assay
  area: evidence
  topic: Anaerobic syntrophic propionate-oxidizing methanogenic coculture HPLC/GC-TCD
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#FPar1, xml:#FPar2, xml:#FPar7,
    xml:#Sec4) and pinned METPO (METPO:1002006 (MEASURES_PHENOTYPE), METPO:1000844
    (MEASURES_PHENOTYPE)): operational method, measurement readout (unit ''mM propionate
    day^-1''), 2 sourced control block(s), explicit cmmmech gap, source license, and
    study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:syntrophic-propionate-methanogenesis-coculture-assay
  evidence_ids:
  - src-doloman-2024-pmc10787695
  - metpo-METPO-1002006
  - metpo-METPO-1000844
  - wave3-remediation-rereview
- assessment_id: assay-vibrio-fischeri-lux-bioluminescence-luminometry-assay
  area: evidence
  topic: Vibrio fischeri lux-operon endogenous bioluminescence luminometry and microplate
    assay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#Sec12, xml:#Sec24, xml:#Sec25,
    xml:#Sec5, xml:#Sec6, xml:#Sec7, xml:#Sec9) and pinned METPO (explicit metpo research
    gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved
    source unit)), 2 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay
  evidence_ids:
  - src-pipes-2025-pmc12085384
  - wave3-remediation-rereview
- assessment_id: assay-vibrio-harveyi-bb170-ai2-bioluminescence-bioassay
  area: evidence
  topic: Vibrio harveyi BB170 autoinducer-2 (AI-2) cell-free supernatant bioluminescence
    bioassay scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s1, xml:#s2-1, xml:#s2-2,
    xml:#s2-3, xml:#s3, xml:#s4, xml:#s4-6) and pinned METPO (explicit metpo research
    gap): operational method, measurement readout (unit omitted (qualitative or multi-metric/unresolved
    source unit)), 2 sourced control block(s), explicit cmmmech gap, source license,
    and study limitations match primary source bytes post-remediation with zero unresolved
    Blocker or Major findings.'
  target_ids:
  - AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay
  evidence_ids:
  - src-g-c-2026-pmc13492134
  - wave3-remediation-rereview
- assessment_id: assay-xtt-menadione-tetrazolium-metabolic-activity-assay
  area: evidence
  topic: XTT-menadione 96-well tetrazolium formazan cellular metabolic-activity assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-1, xml:#s2-3-11, xml:#s3-4,
    xml:#s4) and pinned METPO (explicit metpo research gap): operational method, measurement
    readout (unit omitted (qualitative or multi-metric/unresolved source unit)), 1
    sourced control block(s), explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay
  evidence_ids:
  - src-dallastella-2026-pmc13645139
  - wave3-remediation-rereview
- assessment_id: assay-zinc-oxide-agar-solubilization-plate-assay
  area: evidence
  topic: Insoluble zinc oxide (ZnO) agar halo-clearance solubilization index assay
    scientific and provenance fidelity
  outcome: supported
  summary: 'Independently audited against raw JATS XML (xml:#s2-3, xml:#s3-2, xml:#s4-2)
    and pinned METPO (explicit metpo research gap): operational method, measurement
    readout (unit omitted (qualitative or multi-metric/unresolved source unit)), explicit
    controls research gap, explicit cmmmech gap, source license, and study limitations
    match primary source bytes post-remediation with zero unresolved Blocker or Major
    findings.'
  target_ids:
  - AssayMech:zinc-oxide-agar-solubilization-plate-assay
  evidence_ids:
  - src-mahmoud-2024-pmc11302069
  - wave3-remediation-rereview
- assessment_id: wave3-provenance-boundaries-and-saturation-audit
  area: provenance
  topic: Wave 3 source digests, licenses, corpus boundary uniqueness (197 records),
    and append-only history
  outcome: supported
  summary: All 49 new Wave 3 source projections match exact catalogue SHA-256 digests
    and raw XML <permissions> (48 CC-BY-4.0, 1 CC-BY-3.0); all 19 Major findings and
    actionable Minor findings were remediated through 41 append-only assaymech new-history
    EDIT transactions and verified by an independent read-only re-reviewer; zero duplicates
    exist across all 197 records.
  target_ids:
  - AssayMech:agar-dilution-mic-assay
  - AssayMech:ames-salmonella-reverse-mutation-assay
  - AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:antifungal-broth-microdilution-mic-assay
  - AssayMech:aspergillus-cell-free-4-mug-beta-glucuronidase-assay
  - AssayMech:bioelectrochemical-chronoamperometry-eet-assay
  - AssayMech:biofilm-persister-biphasic-time-kill-assay
  - AssayMech:calcofluor-white-fungal-cell-wall-stain-assay
  - AssayMech:carba-np-colorimetric-carbapenemase-assay
  - AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay
  - AssayMech:chemostat-steady-state-exopolymer-yield-assay
  - AssayMech:chromate-reduction-diphenylcarbazide-assay
  - AssayMech:clsm-live-dead-biofilm-3d-architecture-assay
  - AssayMech:coaggregation-spectrophotometric-assay
  - AssayMech:cobalt60-gamma-radiation-cfu-survival-assay
  - AssayMech:d-zone-inducible-clindamycin-resistance-assay
  - AssayMech:dual-boncat-click-translational-activity-assay
  - AssayMech:dual-culture-antifungal-antagonism-plate-assay
  - AssayMech:elastin-congo-red-elastase-assay
  - AssayMech:epithelial-cell-adhesion-cfu-assay
  - AssayMech:fibrin-plate-fibrinolytic-assay
  - AssayMech:galleria-mellonella-larvae-virulence-survival-assay
  - AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay
  - AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay
  - AssayMech:hoechst-33342-polyphosphate-fluorometric-assay
  - AssayMech:luria-delbruck-fluctuation-mutation-rate-assay
  - AssayMech:manganese-lignin-peroxidase-spectrophotometric-assay
  - AssayMech:manganese-oxidation-leucoberbelin-blue-assay
  - AssayMech:methylotrophic-methanol-sole-carbon-growth-assay
  - AssayMech:microaerobic-iron-oxidation-gradient-tube-assay
  - AssayMech:mitomycin-c-prophage-induction-plaque-assay
  - AssayMech:nile-red-pha-granule-fluorescence-assay
  - AssayMech:pairwise-relative-fitness-competition-assay
  - AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay
  - AssayMech:phage-spot-host-range-eop-assay
  - AssayMech:phage-transduction-frequency-cfu-pfu-assay
  - AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay
  - AssayMech:pma-viability-qpcr-ddpcr-assay
  - AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay
  - AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay
  - AssayMech:slide-coagulase-clumping-factor-assay
  - AssayMech:sole-sulfur-source-minimal-growth-assay
  - AssayMech:split-plate-volatile-antagonism-assay
  - AssayMech:syntrophic-propionate-methanogenesis-coculture-assay
  - AssayMech:vibrio-fischeri-lux-bioluminescence-luminometry-assay
  - AssayMech:vibrio-harveyi-bb170-ai2-bioluminescence-bioassay
  - AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay
  - AssayMech:zinc-oxide-agar-solubilization-plate-assay
  evidence_ids:
  - rights-and-history-audit-c6a4d40
  - wave3-remediation-rereview
  - native-gate-c6a4d40
findings: []
actions: []
boundary_decisions:
- action: retain
  target_ids:
  - AssayMech:agar-dilution-mic-assay
  - AssayMech:antifungal-broth-microdilution-mic-assay
  - AssayMech:cefoxitin-disk-diffusion-mrsa-screen-assay
  - AssayMech:d-zone-inducible-clindamycin-resistance-assay
  - AssayMech:carba-np-colorimetric-carbapenemase-assay
  - AssayMech:biofilm-persister-biphasic-time-kill-assay
  rationale: 'Operationally distinct antimicrobial susceptibility, diagnostic-resistance,
    and persister assays beyond existing Kirby-Bauer, bacterial broth microdilution,
    planktonic time-kill, and mCIM/eCIM records: solid antibiotic-incorporated agar
    dilution, CLSI M27-A4 yeast RPMI-1640 microdilution, CLSI 30 ug cefoxitin MRSA
    mecA screen, erythromycin-clindamycin D-zone inducible iMLSB detection, rapid
    acidimetric Carba NP hydrolysis, and biofilm-disrupted biphasic persister survival.'
  evidence_ids:
  - metpo-METPO-2000064
  - metpo-METPO-2000065
  - wave3-remediation-rereview
- action: retain
  target_ids:
  - AssayMech:slide-coagulase-clumping-factor-assay
  - AssayMech:phage-spot-host-range-eop-assay
  - AssayMech:mitomycin-c-prophage-induction-plaque-assay
  - AssayMech:phage-transduction-frequency-cfu-pfu-assay
  rationale: 'Non-overlapping diagnostic and phage-biology workflows: cell-surface
    bound clumping factor (10 s rabbit plasma slide) versus existing secreted free
    tube coagulase; host-range spot panel + reference-normalized EOP, SOS mitomycin-C
    lysogenic prophage induction, and phage-mediated chromosomal/plasmid transduction
    frequency (CFU/PFU) versus existing baseline double-agar plaque titration.'
  evidence_ids:
  - metpo-METPO-1007089
  - wave3-remediation-rereview
- action: retain
  target_ids:
  - AssayMech:bioelectrochemical-chronoamperometry-eet-assay
  - AssayMech:h2-co2-autotrophic-acetogenesis-serum-bottle-hplc-assay
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:anaerobic-hydrogenogenic-co-oxidation-gc-tcd-assay
  - AssayMech:scfa-organic-acid-fermentation-hplc-rid-assay
  - AssayMech:syntrophic-propionate-methanogenesis-coculture-assay
  - AssayMech:phototrophic-anaerobic-light-aerobic-dark-growth-assay
  - AssayMech:sole-sulfur-source-minimal-growth-assay
  rationale: Distinct biogeochemical, bioelectrochemical, syntrophic, and phototrophic
    metabolic assays expanding pinned METPO coverage across Electron transfer (1000805),
    Acetogenesis (1000845), Fermentation (1002005), Syntrophy (1002006), uses as sulfur
    source (2000020), uses for aerobic growth (2000043), and uses for anaerobic growth
    with light (2000051).
  evidence_ids:
  - metpo-METPO-1000805
  - metpo-METPO-1000845
  - metpo-METPO-1002005
  - metpo-METPO-1002006
  - metpo-METPO-2000020
  - metpo-METPO-2000043
  - metpo-METPO-2000051
- action: retain
  target_ids:
  - AssayMech:dual-boncat-click-translational-activity-assay
  - AssayMech:hcr-fish-epifluorescence-cell-enumeration-assay
  - AssayMech:pma-viability-qpcr-ddpcr-assay
  - AssayMech:clsm-live-dead-biofilm-3d-architecture-assay
  - AssayMech:xtt-menadione-tetrazolium-metabolic-activity-assay
  - AssayMech:hoechst-33342-polyphosphate-fluorometric-assay
  - AssayMech:nile-red-pha-granule-fluorescence-assay
  - AssayMech:peptidoglycan-diamino-acid-tlc-chemotaxonomy-assay
  - AssayMech:polar-lipid-2d-tlc-chemotaxonomy-assay
  rationale: Distinct single-cell physiological, viability, polymer-accumulation,
    and chemotaxonomic characterization methods (bio-orthogonal click translation,
    HCR-FISH 16S rRNA fluorescence enumeration, PMA viability qPCR/ddPCR, 3D CLSM
    Comstat2 biofilm architecture, XTT-menadione formazan reduction, Hoechst 33342
    fluorometric polyphosphate, Nile red PHA screening, 6 M HCl peptidoglycan diamino-acid
    TLC, and 2D polar lipid TLC).
  evidence_ids:
  - metpo-METPO-1007077
  - metpo-METPO-2000210
  - wave3-remediation-rereview
- action: retain
  target_ids:
  - AssayMech:galleria-mellonella-larvae-virulence-survival-assay
  - AssayMech:epithelial-cell-adhesion-cfu-assay
  - AssayMech:cobalt60-gamma-radiation-cfu-survival-assay
  - AssayMech:ames-salmonella-reverse-mutation-assay
  - AssayMech:luria-delbruck-fluctuation-mutation-rate-assay
  - AssayMech:pairwise-relative-fitness-competition-assay
  rationale: Distinct host-interaction, radiobiology, mutagenesis, and evolutionary
    fitness assays (invertebrate Galleria survival grounded strictly to parent class
    METPO:1004000 pathogenic to host while keeping 1004002-1004004 CONTEXT_ONLY, mammalian
    epithelial CFU adhesion, Cobalt-60 ionizing gamma D10 survival, Ames Salmonella
    reverse mutagenicity, Luria-Delbruck fluctuation mutation rate, and Malthusian
    pairwise relative fitness competition).
  evidence_ids:
  - metpo-METPO-1004000
  - metpo-METPO-1007072
  - wave3-remediation-rereview
limitations:
- Full coverage applies to the 153 explicitly declared targets (49 Wave 3 microbiology
  operational assays + 104 METPO inventory rows) at commit c6a4d40, bringing the complete
  reviewed corpus to 197 records (188 microbiology operational assays, 6 METPO assay
  concepts, 3 CMM operational assays).
- Operational assay records capture specific primary-study methods and stated limitations
  rather than universal inter-laboratory standardization, detection limits, or organism-level
  phenotypes.
- External supplementary files and cited secondary guidelines (e.g., CLSI M02/M07/M27-A4/M57,
  OECD 471, Minnikin 1984, protocols.io DOIs) were not fetched beyond the 49 retained
  primary PMC JATS XML articles; deferred parameters remain explicit research_gaps.
- All 49 cited Wave 3 primary XML files are durably imported into the local private
  literature store (/Users/marcin/Literature via literature ingest --defer, exit 2)
  and retained in gitignored .temp/agy-20261210-microbio/wave3/selected_xml/, while
  Google Drive synchronization failed in the current session (literature sync exit
  1; publication pending retry).
- Hosted GitHub CI and final merge authorization remain separate user-owned release
  gates; this review does not merge the branch.
notes:
- Three fresh-context independent adversarial reviewers audited the initial 49 Wave
  3 records verbatim against raw PMC JATS XMLs, pinned METPO, and the full 197-record
  corpus, surfacing 0 Blockers, 19 Major findings, and 66 Minor findings (with zero
  duplicates across all 197 records).
- Remediation applied 41 append-only assaymech new-history --action EDIT transactions,
  updated 26 source projections and curation/source-catalogue.json SHA-256 digests,
  synced curation/metpo-role-inventory.json (removing methylotrophic-methanol-sole-carbon-growth-assay
  from METPO:2000043), and updated README.md and docs/seed-provenance.md.
- A fourth fresh-context independent read-only re-reviewer audited all 41 remediated
  records, caught 2 follow-up measurement.evidence omissions and 1 cosmetic duplication
  (fixed via 3 additional EDIT transactions -> 93 Wave 3 sidecars total), and signed
  off PASS at commit c6a4d40 with 0/171 projection digest mismatches, 0/104 METPO
  symmetry mismatches, 0/93 sidecar mismatches, and 0 remaining defects.
- All three prior structured review bundles (initial seed, Wave 1, and Wave 2) remain
  byte-for-byte intact.
related_reviews:
- repository: CultureBotAI/AssayMech
  review_id: 20261210T143003Z-independent-microbio-wave2-cohort
  relationship: extends_microbiology_cohort_wave3
tags:
- microbiology
- wave-3
- domain-saturation
- operational-assays
- independent-review
- adversarial-rereview
- scientific-review
- bounded-selection
```
