---
status: pending
tags: []
subject: Biochemistry
topic: Heavy Metal Poisoning
up: 708
---
# Bisphenol Toxicity

*(Note: The specific biochemical pathways, clinical manifestations, and management protocols for Bisphenol toxicity are not detailed in the provided medical references, which list it broadly under environmental and industrial pollutants. Based on the requested context, comprehensive exam-ready notes on the major conditions associated with Heavy Metal Poisoning and environmental toxicity are provided below.)*

### Heavy Metal Poisoning: Toxicological Overview
Heavy metals (such as [[Lead]], [[Mercury]], [[Arsenic]], and Aluminum) are potent environmental and occupational hazards. They primarily exert their toxicity by binding to essential sulfhydryl groups (-SH) on enzymes, displacing essential cations, and inducing [[oxidative stress]] via the generation of free radicals.

> [!warning] Diagram Alert
> Flowchart detailing the mechanism of heavy metal enzyme inhibition, specifically Lead's effect on Heme Synthesis enzymes and Arsenic's effect on Sulfhydryl enzymes

#### 1. [[Lead Poisoning]] (Plumbism)
Lead is a cumulative, non-biodegradable poison that accumulates primarily in bones (90%), blood (9%), and the brain and kidneys (1%). There is no truly "safe" level; however, blood levels > 10 µg/dL in children and > 25 µg/dL in adults result in toxic manifestations.

*   **Common Sources:** Battery repair, radiator repair, soldering, paints, printed materials, and food adulterants (e.g., lead chromate in curcumin). 
*   **Pathophysiology:**
    *   Inhibits [[heme synthesis]] by directly inactivating two major enzymes: **delta-aminolevulinic acid dehydratase (ALA dehydratase)** and **ferrochelatase**.
    *   Results in increased circulating delta-aminolevulinic acid (ALA) and protoporphyrin.
    *   Inhibits the absorption of [[iron]] and [[calcium]] (one molecule of lead inhibits the absorption of 1000 molecules of calcium).
*   **Clinical Features:**
    *   **Children (Developing Brains):** Mental retardation, learning disabilities, hyperexcitability, [[cerebral palsy]], and lowered IQ (loss of 4-8 points per 10 µg/dL).
    *   **Adults (Acute Toxicity):** Encephalopathy, convulsions, severe [[Definition and Classification of Anemia|anemia]], abdominal colic, and [[Demyelinating Neuropathies\|neuropathy]].
    *   **Pathognomonic Signs:** Blue line along the gums and basophilic stippling of red blood cells (due to agglutination of ribosomes).
*   **Diagnosis:** Elevated blood lead levels, increased urinary [[Heme|ALA]] and coproporphyrin.

> **Mnemonic for Lead Poisoning: LEAD**
> **L** - Lead lines on gingivae (Burton lines) / Learning disabilities
> **E** - Encephalopathy / Erythrocyte basophilic stippling
> **A** - Abdominal colic / Anemia (Microcytic hypochromic)
> **D** - Drops (Wrist/foot drop) / [[Dimercaprol]] (Treatment)

#### 2. [[Mercury Poisoning]]
Mercury poisoning often occurs through industrial exposure, fungicides, and contaminated food sources. 

*   **Elemental Mercury:**
    *   **Exposure:** Inhalation of vapor from broken thermometers, sphygmomanometers, or dental amalgam.
    *   **Clinical Triad (Erethism):** 
        1. Oral lesions ([[gingivitis]], stomatitis, excessive salivation)
        2. Tremor
        3. Psychological changes (insomnia, shyness, memory loss, emotional instability)
*   **Inorganic Mercury:** Found in topical medicines and plastics. Causes acute [[gastritis]] and [[Hemodynamic Pulmonary Edema|pulmonary edema]].
*   **Organic Mercury (Methyl mercury):** 
    *   **Exposure:** Bacterial conversion of mercury wastes in aquatic environments, subsequently accumulating in fish (responsible for the epidemic Minamata disease).
    *   **Clinical Triad:** Dysarthria, ataxia, and visual field constriction.

#### 3. [[Arsenic Toxicity]]
*   **Sources:** Fruit sprays, [[pesticides]], rat poisons, and contaminated groundwater.
*   **Pathophysiology:** Binds strongly to sulfhydryl groups (-SH) of cellular enzymes, interfering with cellular oxidation (e.g., blocks the [[pyruvate dehydrogenase complex]]). Functions as a potent uncoupler of [[Oxidative Phosphorylation|oxidative phosphorylation]], blocking ATP generation.
*   **Clinical Features:** Severe anaphylactic reactions, dizziness, cramps, [[paralysis]], and [[Pre-Hepatic Jaundice|intravascular hemolysis]] resulting in hemoglobinuria. Can be detected in hair and nails long after exposure.

#### 4. Aluminum Toxicity
*   **Sources:** Packing materials, paint pigments, cosmetics, antacids, and cooking vessels.
*   **Pathophysiology:** Stimulates free radical production and prevents the absorption of calcium, [[phosphorus]], and iron. 
*   **Clinical Features:** Precipitates Alzheimer precursor proteins leading to early-onset [[Alzheimer's disease]] or severe [[Vascular Dementia|dementia]]. Also linked to [[osteomalacia]] and microcytic hypochromic anemia.

---

### Heavy Metal Antidotes and Chelation Therapy
Prompt administration of [[chelating agents]] is required to safely excrete heavy metals through the urine. They function by binding the metal ions strongly, pulling them from their complexed states with bodily enzymes.

| Toxic Metal | Preferred Chelating Agents / Antidotes |
| :--- | :--- |
| **Lead** | Calcium disodium versenate (EDTA), Dimercaprol (BAL), [[D-penicillamine]], Dimercaptosuccinic acid (DMSA) |
| **Mercury** | Dimercaprol derivatives, D-penicillamine, N-acetylcysteine |
| **Arsenic** | British antilewisite (BAL / Dimercaprol) |
| **[[Copper]]** (e.g., [[Wilson's disease]]) | D-penicillamine, Trientene, [[Zinc]] |
| **Iron** (e.g., [[Hemochromatosis]]) | [[Desferrioxamine]] |

---

### Endogenous Mineral Toxicity (Metabolic Accumulation)
Occasionally, heavy metal poisoning occurs not from external pollutants, but from genetic metabolic derangements that fail to excrete dietary metals.

*   **Wilson's Disease (Hepatolenticular Degeneration):** An autosomal recessive defect in the ATP7B gene encoding a copper-binding ATPase. Causes massive copper accumulation due to failed biliary excretion. Manifests with hepatic cirrhosis, basal ganglia degeneration, and the pathognomonic Kayser-Fleischer rings around the cornea.
*   **Hemochromatosis:** Excessive deposits of iron in the form of hemosiderin. Causes a clinical triad known as Bronze diabetes: micronodular cirrhosis, [[diabetes mellitus]] (from pancreatic islet destruction), and distinct skin pigmentation.


---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
