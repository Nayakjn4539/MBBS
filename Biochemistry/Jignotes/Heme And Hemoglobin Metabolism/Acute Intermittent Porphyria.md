---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 557
---

# Acute Intermittent Porphyria

### Acute Intermittent Porphyria (AIP)

**Acute intermittent porphyria** is the most common of the acute hepatic [[porphyrias]]. It is a rare, genetic metabolic disorder involving a defect in the heme biosynthesis pathway, leading to the toxic accumulation of porphyrin precursors. 

#### Enzyme Defect and Genetics
*   **Defective Enzyme:** Hydroxymethylbilane synthase (HMBS), which is also historically known as porphobilinogen deaminase (PBGD) or uroporphyrinogen I synthase.
*   **Mode of Inheritance:** Autosomal dominant. (Note: Only about 10% to 20% of gene carriers ever become symptomatic during their lifetime).
*   **Affected Organ:** The enzyme defect is expressed primarily in the liver, classifying it as a hepatic porphyria.

> [!warning] Diagram Alert
> flowchart of heme biosynthesis pathway highlighting the enzyme block at hydroxymethylbilane synthase and subsequent accumulation of ALA and PBG

#### Pathophysiology
1.  **Metabolic Block:** The deficiency of hydroxymethylbilane synthase prevents the proper conversion of [[porphobilinogen]] into hydroxymethylbilane.
2.  **Precursor Accumulation:** This block leads to the massive accumulation of the upstream precursors delta-aminolevulinic acid (ALA) and porphobilinogen (PBG) in body tissues and fluids.
3.  **Loss of Feedback Inhibition:** Because [[heme]] is not being produced adequately, there is an absence of the normal negative feedback on [[ALA synthase]] (ALAS1), the rate-limiting enzyme of the pathway.
4.  **Derepression:** The low levels of intracellular heme cause a derepression of the *ALAS1* gene, further accelerating the overproduction of ALA and PBG. 

#### Clinical Manifestations
AIP typically presents with intermittent acute attacks that usually begin after puberty. Women are more prone to these attacks. The condition involves neurovisceral symptoms, but **importantly lacks cutaneous symptoms**.

*   **Gastrointestinal Symptoms (Visceral):** 
    *   **Acute abdominal pain** (the most common presenting symptom; often severe and mimicking an acute abdomen).
    *   Severe nausea, vomiting, and [[constipation]].
*   **Neurological and Psychiatric Symptoms:**
    *   Peripheral [[Demyelinating Neuropathies|neuropathy]] leading to marked weakness in the arms and legs.
    *   Neuropsychiatric disturbances ranging from anxiety, confusion, and insomnia to severe delirium, psychosis, and [[seizures]]. 
*   **Cardiovascular Signs:** 
    *   [[Tachycardia]] (the most common physical sign).
    *   Moderate [[Systemic hypertension|hypertension]].
*   ***Absence of Photosensitivity:*** Because the enzyme block occurs *prior* to the formation of true porphyrinogens or [[porphyrins]] (which are the compounds that react with UV light to cause skin damage), **patients with AIP are not photosensitive.**

#### Precipitating Factors 
Attacks in susceptible individuals are frequently triggered by factors that induce the synthesis of [[cytochrome P450]] enzymes in the liver, which heavily consumes available heme and subsequently ramps up ALA synthase activity.
*   **Offending Drugs:** [[Barbiturates]], griseofulvin, [[phenytoin]], [[sulfonamides]], and excess alcohol.
*   **Hormonal Changes:** Steroid hormones, notably [[oral contraceptive pills]] or endogenous changes during the menstrual cycle.
*   **Metabolic Stress:** Fasting, severe caloric restriction, or intercurrent infections.

#### Laboratory Diagnosis

| Diagnostic Test | Finding in Acute Intermittent Porphyria |
| :--- | :--- |
| **Urine Color** | Usually normal and colorless when freshly voided, but darkens to a **red-wine color** (or dark brown/red) upon standing in air or sunlight due to the photo-oxidation of colorless porphobilinogen into colored porphobilin and porphyrin. |
| **Urine Precursors** | Massively elevated levels of delta-aminolevulinic acid (ALA) and porphobilinogen (PBG). |
| **Ehrlich's Test** | **Positive**. The addition of Ehrlich's reagent to urine forms a red aldehyde compound with PBG that is *insoluble in chloroform* (Watson-Schwartz test differentiates it from urobilinogen). |
| **Genetics / Enzyme Assay** | Decreased activity of porphobilinogen deaminase in erythrocytes; mutation analysis of the *HMBS* gene. |

#### Management and Treatment
*   **Avoidance of Triggers:** Strict avoidance of fasting, alcohol, and porphyrinogenic drugs (e.g., barbiturates).
*   **Symptomatic Support:** Appropriate administration of [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] for pain and antiemetics for vomiting.
*   **Carbohydrate Loading:** High carbohydrate diet or intravenous [[glucose]] infusion. Glucose represses the synthesis of ALA synthase.
*   **Hematin / Hemin Therapy:** Intravenous hematin (or hemin) is the specific treatment of choice for severe attacks. It replenishes the intracellular heme pool, which potently represses the synthesis of ALA synthase via negative feedback, thereby stopping the accumulation of toxic precursors.
*   **Recent Therapeutic Advances:** Liver-directed gene therapy using adeno-associated viral vectors (AAV-HMBS) and hepatic targeted RNA interference (RNAi) therapy designed to inhibit ALAS-1 mRNA are being utilized to prevent drug-induced AIP attacks.

#### Easy-to-Remember Mnemonic
**The 6 P's of AIP:**
1. **P**orphobilinogen deaminase deficiency (the defective enzyme)
2. **P**ain in abdomen (severe, unexplained)
3. **P**sychological symptoms (anxiety, confusion, madness)
4. **P**olyneuropathy (weakness)
5. **P**ort-wine urine (darkens on exposure to light/air)
6. **P**recipitated by **P**450 inducers, **P**ills (OCPs), and **P**oor diet (fasting)
*(Bonus: **P**hotosensitivity is **P**ositively absent!)*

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
