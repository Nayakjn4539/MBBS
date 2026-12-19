---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 588
---

# Porphyrin Diagnosis

The diagnosis of [[porphyrias]] relies on a combination of clinical evaluation and specific biochemical tests to identify the accumulation of [[porphyrins]] or their precursors, such as delta-aminolevulinic acid (ALA) and [[porphobilinogen]] (PBG), in blood, urine, or feces.

### Clinical Approach to Diagnosis
The initial diagnostic approach is guided by the patient's major clinical manifestations:
*   **Neurovisceral Symptoms:** (e.g., severe abdominal pain, neuropathy, psychiatric disturbances). These are characteristic of acute hepatic porphyrias. The first-line investigation is the measurement of **spot urine delta-aminolevulinic acid (ALA)** and **porphobilinogen (PBG)**. 
*   **Cutaneous Photosensitivity:** (e.g., blisters, itching, or burning sensations upon sun exposure). This is indicative of porphyrias where intact tetrapyrroles accumulate. The first-line investigation is the measurement of **plasma porphyrins**.

### Laboratory Tests for Porphyrins and Precursors

#### 1. Detection of Porphobilinogen (PBG)
*   **Watson-Schwartz Test**: This is a classic biochemical test used to detect the presence of PBG and urobilinogen in the urine.
    *   **Principle**: It utilizes **Ehrlich's reagent** (p-dimethylaminobenzaldehyde in concentrated hydrochloric acid) to form a colored complex.
    *   **Procedure**:
        1. Mix equal volumes of fresh urine and Ehrlich's reagent.
        2. Allow to stand for 3 minutes.
        3. Add saturated aqueous sodium acetate (2 volumes) and leave for 3 minutes.
        4. Add a few milliliters of chloroform and shake thoroughly.
    *   **Interpretation**: Both porphobilinogen and urobilinogen react to form a red aldehyde compound. However, their solubilities differ. The red pigment formed by PBG is **insoluble in chloroform** and remains in the upper aqueous phase. The pigment formed by urobilinogen is soluble in chloroform and moves to the lower organic phase. A persistent red color in the aqueous phase constitutes a positive test for PBG, highly suggestive of **[[Acute Intermittent Porphyria]] (AIP)**.
*   **Hoesch Test**: Another specific test used to confirm the presence of PBG without the interference of urobilinogen.

#### 2. Detection of Porphyrins
*   **Ultraviolet (UV) Fluorescence**:
    *   Porphyrins possess conjugated double bonds that allow them to absorb light and emit fluorescence. Under a **Wood's lamp** (UV light), accumulated porphyrins emit a strong **red fluorescence**.
    *   This property is utilized for screening urine, feces, or blood samples. For instance, in **Erythropoietic Protoporphyria (EPP)**, erythrocytes exhibit a striking red fluorescence under a fluorescence microscope at 620 nm.
    *   In **[[Congenital Erythropoietic Porphyria]] (CEP)**, teeth may show reddish fluorescence under UV light, a condition known as erythrodontia.
*   **Spectrophotometry**:
    *   All porphyrins exhibit a characteristic, sharp absorption band near 400 nm, known as the **Soret band**.
    *   Following extraction with appropriate solvents, specific porphyrins (like uroporphyrins and coproporphyrins) can be identified and quantified using spectrophotometric methods. 

#### 3. Confirmatory Diagnostics
*   **Enzyme Analysis**: Measuring the specific activity of enzymes in the heme biosynthesis pathway (e.g., assaying hydroxymethylbilane synthase in erythrocytes) can identify the exact enzymatic block.
*   **Mutation Analysis**: [[Molecular Diagnostics|Genetic testing]] is the gold standard and definitive confirmatory test for all porphyrias, allowing for precise identification of the genetic defect and facilitating family screening.

> [!warning] Diagram Alert
> Flowchart detailing the algorithmic approach to the diagnosis of porphyrias based on clinical presentation (neurovisceral vs cutaneous) and corresponding first-line lab investigations

### Diagnostic Findings in Selected Porphyrias

| Type of Porphyria | Deficient Enzyme | Primary Accumulated Metabolites | Key Laboratory Findings |
| :--- | :--- | :--- | :--- |
| **Acute Intermittent Porphyria** (AIP) | Hydroxymethylbilane synthase (PBG deaminase) | ALA, PBG | Elevated urinary ALA and PBG; Urine darkens on exposure to light/air |
| **[[Porphyria Cutanea Tarda]]** (PCT) | Uroporphyrinogen decarboxylase | Uroporphyrin | Elevated urinary uroporphyrin I; Urine appears red-brown |
| **Congenital Erythropoietic Porphyria** (CEP) | Uroporphyrinogen III synthase | Uroporphyrin I, Coproporphyrin I | Port-wine urine; Erythrodontia (red fluorescence of teeth under UV) |
| **Erythropoietic Protoporphyria** (EPP) | Ferrochelatase | Protoporphyrin | Elevated RBC and fecal protoporphyrin IX; RBCs fluoresce red |

**Mnemonic:**
To remember the separation in the Watson-Schwartz Test:
**"PBG stays on Top (Aqueous), Uro Goes Below (Chloroform)"**
*   **P**orphobilinogen is **P**olar (water-soluble, stays in the aqueous phase).
*   **U**robilinogen goes **U**nder (chloroform phase).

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
