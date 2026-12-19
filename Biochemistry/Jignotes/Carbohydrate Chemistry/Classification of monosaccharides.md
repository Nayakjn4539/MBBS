---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 153
---

# Classification of monosaccharides and carbon atom count)


[[Monosaccharides]], also known as simple sugars, are the fundamental building blocks of all [[carbohydrates]]. They consist of a single polyhydroxy aldehyde or polyhydroxy ketone unit and cannot be further hydrolyzed into simpler carbohydrate forms. The general empirical formula for most monosaccharides is **$(CH_2O)_n$**, where $n$ is 3 or more. 

They are primarily classified based on two parameters: the **type of functional group** they possess and the **number of carbon atoms** in their backbone.

> [!warning] Diagram Alert
> flowchart showing the classification of monosaccharides based on functional group and carbon atom count

### 1. Classification Based on Functional Groups
Monosaccharides are categorized into two major groups depending on whether they contain an aldehyde group or a keto group.

*   **Aldoses**: Sugars containing an aldehyde (-CHO) functional group. This group is typically located at the terminal end (Carbon-1) of the carbon chain. 
    *   *Examples*: [[Glucose]], [[galactose]], glyceraldehyde.
*   **Ketoses**: Sugars containing a ketone (C=O) functional group. This group is typically located at Carbon-2 of the chain. 
    *   *Examples*: [[Fructose]], dihydroxyacetone.
    *   *Nomenclature Note*: Ketoses often have the suffix **"-ulose"** added to their generic name (e.g., ribulose, xylulose), though exceptions like fructose exist.

### 2. Classification Based on Number of Carbon Atoms
Depending on the number of carbon atoms in their main chain, monosaccharides are classified sequentially from three to nine carbons.

*   **Trioses (3 Carbons)**: The simplest carbohydrates.
*   **Tetroses (4 Carbons)**
*   **[[Pentoses]] (5 Carbons)**
*   **[[Common Sugar Substrates#Hexoses|Hexoses]] (6 Carbons)**: The most abundant and biologically significant group.
*   **Heptoses (7 Carbons)**
*   **Nanoses (9 Carbons)**: e.g., Neuraminic acid.

*Mnemonic to remember the carbon chain order (3 to 7 carbons):* 
**T**hree **T**iny **P**enguins **H**ug **H**ippos 
(**T**riose, **T**etrose, **P**entose, **H**exose, **H**eptose)

### 3. Combined Classification (Exam-Ready Master Table)
In biochemical nomenclature, the functional group and carbon count classifications are merged together (e.g., an aldose with 6 carbons is an **aldohexose**; a ketose with 5 carbons is a **ketopentose**). 

| Number of Carbon Atoms | Generic Name | Aldoses (Aldehyde Group) | Ketoses (Keto Group) |
| :--- | :--- | :--- | :--- |
| **3 Carbons** | Trioses | Glyceraldehyde | Dihydroxyacetone |
| **4 Carbons** | Tetroses | Erythrose | Erythrulose |
| **5 Carbons** | Pentoses | Ribose, Xylose, Arabinose | Ribulose, Xylulose |
| **6 Carbons** | Hexoses | Glucose, Galactose, [[Mannose]] | Fructose |
| **7 Carbons** | Heptoses | Glucoheptose | Sedoheptulose |

### 4. Biological Significance of Specific Monosaccharides

#### Trioses (3C)
*   **Glyceraldehyde** & **Dihydroxyacetone**: Crucial intermediate products in the central energy-yielding pathway of **[[glycolysis]]**. 
*   Dihydroxyacetone serves as a precursor for [[glycerol]], required for the synthesis of [[triacylglycerols]] and [[phospholipids]].

#### Tetroses (4C)
*   **Erythrose**: Found in cells as [[Classification of monosaccharides#Classification of monosaccharides and carbon atom count)|Classification of monosaccharides and carbon atom count)]]; it is a key intermediate in the **[[hexose monophosphate shunt]]** (HMP shunt / Pentose phosphate pathway).

#### Pentoses (5C)
*   **Ribose**: Essential structural constituent of **RNA** and vital coenzymes like [[Adenosine Triphosphate|ATP]], [[NAD]], NADP, and FAD.
*   **Deoxyribose**: Structural constituent of **[[DNA]]**.
*   **Ribulose** & **Xylulose**: Intermediates in the pentose phosphate pathway.
*   **L-Xylulose**: An intermediate in the [[uronic acid pathway]]; it is excreted in the urine in the benign genetic condition known as **[[Pentoses#Essential Pentosuria|essential pentosuria]]**.

#### Hexoses (6C)
*   **Glucose (Dextrose)**: The universal "sugar fuel" of life, major metabolic fuel for mammals, and the *exclusive* fuel for mature [[Red Cells|erythrocytes]] under normal conditions. 
*   **Fructose**: The sweetest naturally occurring sugar, found in honey and fruit juices. It is also the primary energy source for spermatozoa and is highly concentrated in [[seminal fluid]].
*   **Galactose**: A key constituent of [[lactose]] (milk sugar) synthesized in the lactating mammary gland. It is also an important component of [[glycolipids]], [[Mucopolysaccharides#Proteoglycans|proteoglycans]], and [[glycoproteins]].
*   **Mannose**: Found in plant polysaccharides and mammalian glycoproteins. 

#### Heptoses (7C)
*   **Sedoheptulose**: Found as a phosphate derivative (sedoheptulose 7-phosphate), functioning as an important intermediate in the hexose monophosphate shunt.

> [!warning] Diagram Alert
> structural formulas of d-glucose as an aldohexose and d-fructose as a ketohexose showing the location of the carbonyl groups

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
