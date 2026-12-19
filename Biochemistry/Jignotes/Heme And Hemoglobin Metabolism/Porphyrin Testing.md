---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 584
---
# Porphyrin Testing

### Principles of Porphyrin Detection

The biochemical detection of [[porphyrins]] and their precursors (delta-aminolevulinic acid and [[porphobilinogen]]) is the cornerstone of diagnosing a [[porphyria]]. These molecules possess unique physical and chemical properties that allow for their rapid identification in the clinical laboratory.

*   **[[Radiation Carcinogenesis|Ultraviolet light]] fluorescence:** Porphyrins dissolved in strong mineral acids or organic solvents emit a strong red fluorescence when illuminated by ultraviolet light (such as a Wood's lamp). This property is highly sensitive for detecting trace amounts of free porphyrins in bodily fluids, teeth (erythrodontia), and tissues.
*   **Spectrophotometry:** The conjugated double bond system of the porphyrin ring results in characteristic light absorption patterns. All porphyrins exhibit a sharp, intense absorption band near 400 nm known as the Soret band. Two other narrower bands are also visible: the alpha-band at 559 nm and the beta-band at 527 nm.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise laboratory algorithmic approach to a patient presenting with suspected porphyria, branching based on neurovisceral symptoms versus cutaneous photosensitivity

### First-Line Investigations

Clinical presentation dictates the initial laboratory approach for porphyrin testing:
1.  **Neurovisceral Symptoms (e.g., abdominal pain, neuropathy):** Test spot urine for porphobilinogen (PBG) and delta-aminolevulinic acid ([[Heme|ALA]]).
2.  **Cutaneous Photosensitivity:** Test plasma for total porphyrins and perform a fecal porphyrin screen.

### Specific Laboratory Tests

#### 1. Watson-Schwartz Test 
This is a classic, rapid screening test used to detect the presence of porphobilinogen (PBG) in the urine, which is highly indicative of [[acute intermittent porphyria]] (AIP). 

*   **Reagent used:** Ehrlich's reagent (p-dimethylaminobenzaldehyde in concentrated HCl).
*   **Procedure:** 
    1. Mix equal volumes of fresh urine and Ehrlich's reagent.
    2. Add saturated aqueous sodium acetate. 
    3. Both PBG and urobilinogen will react to form a visible red aldehyde compound.
*   **Differentiation:** Because urobilinogen also yields a red color, an extraction step using chloroform is performed.
    *   **Urobilinogen** is soluble in chloroform (the red color moves to the bottom organic layer).
    *   **Porphobilinogen** is insoluble in chloroform (the red color remains in the upper aqueous layer).

> **Mnemonic:** **P**BG stays in the **P**ool (aqueous phase); **U**robilinogen goes **U**nder (chloroform phase).

#### 2. Hoesch Test
An alternative rapid screening test for PBG that does not cross-react with urobilinogen, utilizing an inverse addition of Ehrlich's reagent in strongly acidic conditions.

#### 3. Urine Color Assessment
*   Urine containing high levels of precursors (ALA and PBG) is typically colorless when freshly voided.
*   Upon standing and exposure to sunlight and ambient air, the colorless porphobilinogen undergoes photo-oxidation and polymerizes into colored porphobilin and porphyrins, turning the urine to a characteristic red-wine or dark brown color. 

### Diagnostic Findings in Specific Porphyrias

A definitive diagnosis relies on identifying the specific pattern of accumulated porphyrins and their precursors in urine, feces, and erythrocytes.

| Porphyria Type | Deficient Enzyme | Primary Accumulated Metabolites (Specimen) |
| :--- | :--- | :--- |
| **Acute Intermittent Porphyria (AIP)** | Hydroxymethylbilane synthase / PBG deaminase | **Urine:** Highly increased ALA and PBG. |
| **[[Porphyria Cutanea Tarda]] (PCT)** | Uroporphyrinogen decarboxylase | **Urine:** Highly increased uroporphyrin I. |
| **[[Congenital Erythropoietic Porphyria]] (CEP)** | Uroporphyrinogen III synthase | **Urine/Feces/RBCs:** Highly increased uroporphyrin I and coproporphyrin I. |
| **Hereditary Coproporphyria (HCP)** | Coproporphyrinogen oxidase | **Urine:** ALA, PBG, coproporphyrin III. <br>**Feces:** coproporphyrin III. |
| **Variegate Porphyria (VP)** | Protoporphyrinogen oxidase | **Urine:** ALA, PBG, coproporphyrin III. <br>**Feces:** protoporphyrin IX. |
| **Erythropoietic Protoporphyria (EPP)** | Ferrochelatase | **RBCs/Feces:** Highly increased protoporphyrin IX (free, not complexed with zinc). RBCs show red fluorescence. |
| **[[Lead Poisoning]]** (Acquired) | [[ALA dehydratase]] & Ferrochelatase | **Urine:** Increased ALA and coproporphyrin. <br>**RBCs:** Increased protoporphyrin (Zinc-complexed). |

### Confirmatory Testing
While biochemical measurement of porphyrins provides a clinical diagnosis, the ultimate confirmatory tests involve:
1.  **Enzyme assay:** Measuring specific enzyme activity levels in erythrocytes, lymphocytes, or cultured fibroblasts (e.g., measuring PBG deaminase activity in RBCs for AIP).
2.  **Mutation analysis:** Direct genetic sequencing to identify the precise gene defect, which is the gold standard for definitive diagnosis and for screening asymptomatic family members.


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
