---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 132
---

# Isomerism

### Isomerism in Biochemistry

**Isomerism** refers to the phenomenon where two or more compounds possess an identical molecular formula but differ in their structural arrangement or spatial orientation. These differing compounds are known as **isomers**. 

In the context of Enzymology and [[Enzymes#Enzyme Kinetics|Enzyme Kinetics]], isomerism is highly significant because [[Enzyme|enzymes]] exhibit strict **stereospecificity** (optical specificity). An enzyme typically recognizes and catalyzes a reaction for only *one* specific isomer of a substrate, making the study of isomers fundamental to understanding enzyme-substrate interactions. 

---

### Enzyme Stereospecificity
Enzymes are highly specific three-dimensional [[Protein|proteins]] that form an enzyme-substrate complex based on precise structural complementarity. 
*   **Optical Specificity**: Human enzymes exclusively metabolize **D-carbohydrates** and **L-amino acids**. 
*   **Geometric Specificity**: For instance, succinate dehydrogenase oxidizes succinic acid specifically to **fumaric acid** (a *trans* isomer), but it will not produce its *cis* isomer, **maleic acid**.

---

### Types of Isomerism 
Isomerism is most prominently observed in [[carbohydrates]] and [[fatty acids]]. The major types of isomerism include:

#### 1. Ketose-Aldose Isomerism (Functional Isomerism)
Isomers that share the same molecular formula but have different functional groups (an aldehyde vs. a ketone group).
*   **Example:** [[Glucose]] (an aldose) and [[Fructose]] (a ketose) both share the formula C6H12O6.

#### 2. D and L Isomerism (Enantiomerism)
Stereoisomers that are non-superimposable mirror images of each other are called enantiomers. In biochemistry, this is determined by the spatial arrangement of the -OH group on the penultimate carbon (the chiral carbon furthest from the functional group) relative to the reference molecule **glyceraldehyde**.
*   **D-Isomer:** The -OH group on the penultimate carbon is on the **Right**.
*   **L-Isomer:** The -OH group on the penultimate carbon is on the **Left**.
*   **Example:** D-Glucose and L-Glucose.

> [!warning] Diagram Alert
> structural differences between D and L glucose enantiomers showing the position of the OH group on the penultimate carbon

#### 3. Optical Isomerism
This refers to the ability of a chiral molecule to rotate the plane of polarized light. 
*   **Dextrorotatory (+ or d):** Rotates light to the right. (e.g., naturally occurring D-glucose is dextrorotatory, hence sometimes called dextrose).
*   **Levorotatory (- or l):** Rotates light to the left. (e.g., naturally occurring D-fructose is levorotatory). 
*   *Note:* D/L nomenclature does not dictate +/- optical rotation.

#### 4. Epimerism
Epimers are diastereomers (non-mirror image stereoisomers) that differ in configuration around **only one specific carbon atom** (other than the carbonyl carbon).
*   **Example:** Glucose and [[Galactose]] are C-4 epimers.
*   **Example:** Glucose and [[Mannose]] are C-2 epimers.

> **Mnemonic for Glucose Epimers:**
> **"GM-24"** or **"MC-Square and G-Force"**
> **M**annose is the C-**2** epimer.
> **G**alactose is the C-**4** epimer.

> [!warning] Diagram Alert
> Structural comparison showing C2 and C4 epimers of glucose, mannose, and galactose

#### 5. Anomerism
When open-chain monosaccharides undergo cyclization, the carbonyl carbon (aldehyde or ketone group) becomes a new chiral center known as the **anomeric carbon**. Isomers differing only at this carbon are called **anomers**.
*   **Alpha anomer ($\alpha$):** The -OH group attached to the anomeric carbon is below the plane of the ring.
*   **Beta anomer ($\beta$):** The -OH group attached to the anomeric carbon is above the plane of the ring.
*   **[[Stereoisomers of Carbohydrates#Mutarotation|Mutarotation]]:** The spontaneous change in specific optical rotation when an alpha or beta anomer dissolves in water and equilibrates to a mixture of both forms.

#### 6. Cis-Trans Isomerism (Geometric Isomerism)
Depends on the spatial arrangement of groups around a rigid double bond. Highly relevant in [[unsaturated fatty acids]] and metabolic intermediates.
*   **Cis-isomer:** Bulky groups are on the same side of the double bond (creates a "kink" in fatty acid chains).
*   **Trans-isomer:** Bulky groups are on opposite sides (linear structure, similar to saturated fats).

---

### Class 5 Enzymes: Isomerases
In the International Union of Biochemistry (IUB) classification, **Class 5** enzymes are dedicated to the interconversion of isomers. They catalyze geometric, structural, or spatial changes within a single molecule.

| Subclass of Isomerase | Function | Clinical / Biochemical Example |
| :--- | :--- | :--- |
| **Racemases** | Interconvert D and L isomers. | Methylmalonyl CoA racemase (converts D-methylmalonyl CoA to L-methylmalonyl CoA during odd-chain fatty acid metabolism). |
| **Epimerases** | Interconvert epimers at a single chiral center. | UDP-glucose epimerase (interconverts [[Glycogenesis 1\|UDP-glucose]] and [[Fructose and Galactose Metabolism\|UDP-galactose]]). |
| **Cis-Trans Isomerases** | Interconvert *cis* and *trans* geometric isomers. | Retinol isomerase (converts trans-retinal to 11-cis-retinal in the visual cycle). |
| **Mutases** | Catalyze intramolecular transfer of a functional group (e.g., a phosphate). | Phosphoglucomutase (converts Glucose-1-phosphate to Glucose-6-phosphate in glycogen metabolism). |
| **Aldose-Ketose Isomerases** | Interconvert aldoses and ketoses. | Phosphohexose isomerase (converts Glucose-6-phosphate to Fructose-6-phosphate during [[glycolysis]]). |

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
