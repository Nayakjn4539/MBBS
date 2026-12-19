---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 280
---

# Disorders of Electron Transport Chain

### Disorders of the Electron Transport Chain (OXPHOS Diseases)

Disorders of the Electron Transport Chain (ETC) or [[Oxidative Phosphorylation]] (OXPHOS) primarily arise from mutations in either [[mitochondrial DNA]] (mtDNA) or nuclear DNA (nDNA). Because these defects impair cellular ATP production, they predominantly affect tissues with high energy demands, such as the [[central nervous system]], skeletal muscle, [[cardiac muscle]], the kidneys, and the liver. 

> [!warning] Diagram Alert
> Flowchart illustrating the components of the electron transport chain (Complex I-IV and ATP synthase) highlighting the specific sites of common genetic mutations and toxin inhibitions

#### General Clinical Manifestations
Mitochondrial OXPHOS diseases often present with a cluster of systemic features due to widespread cellular energy failure:
*   **Nervous System:** Seizures, dementia, movement disorders, and encephalopathy.
*   **Eyes:** [[Retinitis Pigmentosa and Night Blindness|Retinitis pigmentosa]], [[optic atrophy]], [[ptosis]], and sudden-onset blindness.
*   **Heart:** Cardiomyopathy and cardiac conduction defects.
*   **Kidneys:** Fanconi's syndrome (with loss of metabolites in urine).
*   **Skeletal Muscles:** Myopathy, exercise intolerance, and myoglobinuria.

#### Specific Genetic OXPHOS Disorders

| Disease Name | Impaired Component / Defect | Key Clinical Features |
| :--- | :--- | :--- |
| **LHON (Leber's Hereditary Optic Neuropathy)** | [[Complex I]] (NADH-CoQ reductase) defect; single base mutations (e.g., Arg to His) in ND1, ND4, ND6 genes. | Sudden-onset blindness in early adulthood due to death of the [[optic nerve]] / neuroretinal degeneration, cardiac conduction defects. |
| **MELAS** | Complex I or [[Complex IV]] (Cytochrome oxidase) deficiency. | [[Metabolic Acidosis\|Lactic acidosis]], stroke-like episodes, myopathy, seizures, [[Vascular Dementia\|dementia]]. |
| **MERRF** | Mutations in mitochondrial tRNA genes. | Myoclonic epilepsy, myopathy (characterized by ragged red fibers), dementia. |
| **Leigh Syndrome (Subacute Necrotizing Encephalomyelopathy)** | Defects in Complex I (NDUFS gene), [[ATP synthase]], ETC, or [[Pyruvate Dehydrogenase Complex]]. Can affect nDNA or mtDNA. | Progressive neurodegeneration, movement disorders, severe lactic acidosis. |
| **Luft's Disease** | Defect in controlling oxygen utilization in mitochondria (severe uncoupling of oxidative phosphorylation). | General weakness, excessive perspiration, high caloric intake without weight gain, and an excessively elevated [[Basal Metabolic Rate]] (BMR). |
| **Fatal Infantile Mitochondrial Myopathy** | Severe diminution or total absence of most [[oxidoreductases]] of the respiratory chain. | Severe myopathy, renal dysfunction, often fatal in infancy. |

> *Mnemonic to remember MELAS features:*
> **M**itochondrial **E**ncephalopathy
> **L**actic **A**cidosis
> **S**troke-like episodes

> *Mnemonic to remember MERRF features:*
> **M**yoclonic **E**pilepsy
> **R**agged **R**ed **F**ibers

#### Toxin-Induced (Acquired) ETC Disorders
Acquired ETC disorders occur when exogenous toxins or drugs directly inhibit complexes of the respiratory chain, immediately halting the transfer of electrons to molecular oxygen and arresting ATP synthesis.

##### 1. [[Cyanide Poisoning]]
*   **Mechanism:** Cyanide binds tightly to the ferric (Fe3+) iron of cytochrome oxidase (Complex IV).
*   **Pathophysiology:** This prevents oxygen from combining with cytochrome oxidase, halting the electron transport chain and resulting in an inability to utilize oxygen. Cellular oxygen metabolism is impaired, shifting the body entirely to anaerobic metabolism.
*   **Clinical Presentation:** Rapid onset of severe lactic acidosis, sweet almond smell in breath, agitation, dyspnea, and potentially death within minutes. Prolonged use of intravenous nitroprusside for hypertensive crises can precipitate cyanide toxicity.
*   **Treatment:** Supportive therapy, 100% oxygen, and administration of antidotes such as amyl nitrite, sodium nitrite (to induce methemoglobin which binds cyanide), and sodium thiosulfate (to convert cyanide into excretable thiocyanate).

##### 2. [[Carbon Monoxide Poisoning]]
*   **Mechanism:** [[Carbon monoxide]] (CO) inhibits Complex IV (cytochrome c oxidase) and simultaneously binds to [[hemoglobin]] (forming carboxyhemoglobin), preventing oxygen delivery to tissues.
*   **Clinical Presentation:** Confusion, symptoms of severe oxygen deprivation, but no classic physical signs of respiratory distress (colorless and odorless gas exposure).
*   **Treatment:** Administration of 100% O2 to displace CO from hemoglobin and the respiratory chain.

#### Pathophysiological Hallmarks
*   **Elevated Lactate-to-Pyruvate Ratio:** Due to the inability of the ETC to oxidize [[NADH]] back to NAD+, the cell relies on [[anaerobic glycolysis]], causing [[pyruvate]] to be reduced into lactate.
*   **Mitochondrial Myopathies:** Muscle biopsies typically reveal characteristic structural abnormalities such as ragged red fibers seen under specific stains.
*   **Maternal Inheritance:** Diseases caused exclusively by mtDNA mutations (like LHON, MERRF, and MELAS) are transmitted strictly from affected mothers to all their offspring, as mitochondria in the zygote are derived from the ovum.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
