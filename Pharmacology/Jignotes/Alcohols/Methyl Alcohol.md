---
status: pending
tags: []
subject: Pharmacology
topic: Alcohols
up: 556
---

# Methyl Alcohol

### Methyl Alcohol (Methanol)

#### Overview
Methyl alcohol, commonly known as methanol or wood alcohol, is a simple two-carbon alcohol predominantly used as an industrial reagent, a solvent in paint removers and shellac, and an ingredient in antifreeze. It is also added to industrial ethyl alcohol to denature it and render it unsafe for human consumption. Methanol has absolutely no therapeutic value and is highly toxic to humans. Ingestion of as little as 8 g (10 mL) to 15 mL can produce severe toxicity, leading to permanent [[blindness]] or even death.

#### Metabolism and Pathophysiology
The toxicity of methanol is not primarily due to the alcohol itself, but rather its toxic metabolites. It is metabolized in the liver through the following enzymatic pathway:

1.  **Oxidation to Formaldehyde:** Methanol is oxidized by the hepatic enzyme alcohol dehydrogenase to form formaldehyde.
2.  **Oxidation to Formic Acid:** Formaldehyde is rapidly converted by aldehyde dehydrogenase into formic acid (formate).

Formic acid is highly toxic and is the primary culprit behind the severe [[metabolic acidosis]] and tissue damage seen in [[Alcohol - Acute and Chronic|methanol poisoning]]. It has a specific and dangerous affinity for the [[optic nerve]] and [[retina]], disrupting mitochondrial function and causing cellular necrosis. 

> [!warning] Diagram Alert
> Flowchart showing the metabolic pathway of methanol conversion to formaldehyde via alcohol dehydrogenase, and then to formic acid via aldehyde dehydrogenase, highlighting the exact blockade sites for fomepizole and ethanol.

#### Clinical Manifestations of Toxicity
The toxic effects of methanol typically exhibit a latency period of 12 to 30 hours post-ingestion as the toxic metabolites slowly accumulate. 

*   **Ocular/Visual Symptoms:** This is the hallmark of methanol toxicity. Patients present with blurred vision, visual field defects, and "snowstorm" vision, which progresses to optic nerve atrophy, retinal injury, and irreversible blindness.
*   **Systemic/Metabolic:** Accumulation of formic acid produces a profound high anion gap metabolic acidosis.
*   **Central Nervous System (CNS):** Headache, [[vertigo]], delirium, [[seizures]], stupor, and [[coma]]. Death is ultimately caused by respiratory failure secondary to severe CNS depression.
*   **Gastrointestinal (GI):** Severe [[Chronic abdominal pain|abdominal pain]], nausea, and vomiting (partially associated with pancreatic necrosis).
*   **Cardiovascular:** Hypotension, [[tachycardia]], and cardiac depression.

#### Management and Treatment
Treating methanol poisoning requires a multi-pronged approach focused on preventing the formation of toxic metabolites, correcting [[acidosis]], and removing the alcohol and its byproducts from the bloodstream.

| Treatment Modality | Specific Agents / Interventions | Mechanism & Rationale |
| :--- | :--- | :--- |
| **Specific Antidotes** | Fomepizole | The **drug of choice** (an orphan drug) for methanol poisoning. It acts as a potent, competitive inhibitor of alcohol dehydrogenase, preventing the breakdown of methanol into formaldehyde and formic acid. |
| | [[Effects of Alcohol\|Ethanol]] (Ethyl alcohol) | Used as an alternative if fomepizole is unavailable. Ethanol acts as a competitive substrate with a much higher affinity for alcohol dehydrogenase than methanol, thus halting the production of toxic metabolites. |
| **Alkalinization** | [[Sodium Bicarbonate]] (IV) | Administered to correct the severe metabolic acidosis caused by formic acid accumulation. |
| **Extracorporeal Removal** | Hemodialysis | Highly effective and frequently utilized to directly remove circulating methanol and the already formed toxic acids (formic acid) from the blood. |
| **Cofactor Therapy** | [[Folic Acid\|Folic acid]] / [[Folate]] | Administered as a cofactor to encourage and accelerate the enzymatic breakdown of the toxic formic acid into non-toxic metabolites (carbon dioxide and water). |
| **Supportive Care** | [[Gastric lavage]], Intubation, IV fluids | Gastric lavage may be attempted if the patient presents very early. Airway maintenance and [[positive pressure ventilation]] are crucial in comatose patients or those with severe respiratory depression. |

#### Mnemonic for Methanol Poisoning Treatment
To remember the management steps, use the mnemonic **"FOME"**:
*   **F** - **F**omepizole (or **F**olate/Folic acid)
*   **O** - **O**ptimize pH (Sodium Bicarbonate for acidosis)
*   **M** - **M**ethanol removal via hemodialysis
*   **E** - **E**thanol (alternative competitive inhibitor)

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
