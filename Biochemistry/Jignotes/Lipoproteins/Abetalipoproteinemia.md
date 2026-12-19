---
status: pending
tags: []
subject: Biochemistry
topic: Lipoproteins
up: 412
Date: 2026-09-18
Time: 19:12
video link:
---

# Abetalipoproteinemia

Abetalipoproteinemia, also known as Bassen-Kornzweig syndrome, is a rare, [[autosomal recessive]] inherited disorder of lipid metabolism characterized by the near-total absence of apolipoprotein B-containing lipoproteins in the plasma. It falls under the classification of hypolipoproteinemia.

#### Pathophysiology and Biochemical Defect
The core defect lies in the assembly and secretion of lipid-carrying particles from the liver and intestine:
*   **Genetic Mutation:** The disease is caused by a loss-of-function mutation in the MTTP gene, which encodes the microsomal triglyceride transfer protein ([[National Family Welfare Program|MTP]]).
*   **Enzyme/Protein Function:** Normally, MTP plays a crucial role in loading lipids (like triacylglycerol) onto nascent apolipoprotein B molecules within the [[endoplasmic reticulum]].
*   **Consequence:** Without functional MTP, the body cannot synthesize or secrete lipoproteins that require [[Apolipoproteins|Apo B-48]] (produced in the intestine) or Apo B-100 (produced in the liver). 
*   **Missing Lipoproteins:** This directly results in the complete absence of [[chylomicrons]], [[Very low density Lipoprotein\|VLDL]] (very-low-density lipoproteins), and their derivative, [[Low Density Lipoprotein|LDL]] (low-density lipoproteins or beta-lipoproteins) in the blood.

> [!warning] Diagram Alert
> flowchart showing the normal role of microsomal triglyceride transfer protein in loading lipids onto Apo B-48 and Apo B-100, contrasted with the block occurring in abetalipoproteinemia leading to absent chylomicrons and VLDL

#### Lipid Profile and Laboratory Findings
| Parameter | Finding in Abetalipoproteinemia | Pathological Reason |
| :--- | :--- | :--- |
| **Plasma Triacylglycerols** | Extremely low / Nearly absent | Inability to secrete chylomicrons and VLDL. |
| **Plasma Cholesterol** | Markedly decreased | Absence of LDL, the primary cholesterol-carrying particle. |
| **Apolipoprotein B** | Undetectable | Failure to lipidate and secrete Apo B-100 and Apo B-48. |
| **Tissue Biopsy** | Lipid accumulation in [[Absorption of Carbohydrates\|enterocytes]] and [[Bilirubin Metabolism\|hepatocytes]] | Lipids absorbed from the diet or synthesized in the liver cannot be exported, causing fatty infiltration. |

#### Clinical Manifestations
Because apolipoprotein B-containing particles are essential for the absorption and transport of dietary fats and fat-soluble vitamins, patients typically present in early childhood with a multisystem symptom complex:

**1. Gastrointestinal Symptoms**
*   Severe fat malabsorption.
*   [[Bile Salts|Steatorrhea]] (fatty, foul-smelling stools) and [[Epidemiology & control of acute diarrheal disease\|diarrhea]].
*   [[Failure to thrive]] and stunted physical growth in infancy.

**2. Hematological Symptoms**
*   **Acanthocytosis:** The presence of distorted, thorny or spur-shaped [[Red Cells|erythrocytes]] called acanthocytes. This abnormal morphology occurs due to an altered lipid composition in the red blood cell membrane.
*   **Bleeding manifestations:** Due to a deficiency in the fat-soluble [[Vitamin K|vitamin K]], which is required for the synthesis of certain clotting factors.

**3. Neurological and Ophthalmic Symptoms**
*   **Neuropathy:** Loss of deep-tendon reflexes, impaired proprioception and vibratory sense, [[dysmetria]], ataxia, and a spastic gait. These symptoms closely mimic [[spinocerebellar ataxia]] or Friedreich's ataxia.
*   **Vision Loss:** Development of atypical [[Retinitis Pigmentosa and Night Blindness|retinitis pigmentosa]] (progressive pigmented retinopathy) leading to blindness. 
*   **Mental Retardation:** Can be seen in untreated or severely affected individuals.

**4. Fat-Soluble Vitamin Deficiencies**
*   Since [[vitamin E]] and retinyl esters (Vitamin A) heavily depend on chylomicrons for transport out of the intestine and VLDL for transport out of the liver, these patients suffer profound deficiencies of fat-soluble vitamins.
*   The severe deficiency of vitamin E is the primary culprit behind the devastating neurological degeneration and retinopathy seen in this disorder.

#### Mnemonic for Abetalipoproteinemia
To easily remember the key features, use the **A-B-E-T-A** mnemonic:
*   **A** - Acanthocytosis (thorny red blood cells) / Ataxia
*   **B** - Apo B-48 and Apo B-100 are completely absent
*   **E** - Vitamin E deficiency is severe (causes the neurological symptoms)
*   **T** - [[Triacylglycerols]] are trapped in the intestine/liver
*   **A** - Autosomal recessive inheritance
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
