---
status: pending
tags: []
subject: Biochemistry
topic: Detoxification And Xenobiotics
up: 661
---
# Phase Two reactions

### Phase Two Reactions (Conjugation)

Phase II detoxification involves the chemical combination ([[Conjugation]]) of a Xenobiotic (or a metabolite produced in Phase I detoxification) with an endogenous substance. This process converts lipophilic, potentially toxic compounds into highly polar, water-soluble, and non-toxic metabolites that can be readily excreted via Urine or [[Bile]].

> [!warning] Diagram Alert
> Flowchart illustrating the conversion of lipophilic xenobiotics through Phase I (oxidation/reduction/hydrolysis) into reactive intermediates, followed by Phase II (conjugation) leading to water-soluble excretable products

#### 1. Glucuronidation (Conjugation with Glucuronic Acid)
*   **Most common and important conjugation reaction** in the human body.
*   **Donor Molecule:** UDP-glucuronic acid (derived from the [[Uronic acid pathway]]).
*   **Enzyme:** [[Bilirubin Metabolism|UDP-glucuronyl transferase]] (located in the [[Endoplasmic reticulum]]).
*   **Target Compounds:** Compounds with hydroxyl (phenolic or alcoholic), carbonyl, sulfhydryl, or amino groups.
*   **Clinical Examples:**
    *   **Endogenous:** [[Bilirubin]] is conjugated to Bilirubin diglucuronide for excretion. Deficiencies in this enzyme lead to [[Crigler-Najjar syndrome]] or [[Gilbert's syndrome]].
    *   **Exogenous:** Detoxification of drugs like [[Morphine]], [[Chloramphenicol]], Salicylic acid, and [[Indomethacin]].

#### 2. Sulfation (Conjugation with Sulfate)
*   Used for the detoxification of phenols, alcohols, and aromatic amines into highly acidic and water-soluble Ethereal sulfates.
*   **Donor Molecule:** Phosphoadenosyl phosphosulfate (PAPS), also known as "active sulfate."
*   **Enzyme:** Sulfotransferase.
*   **Clinical Examples:** Phenol, Cresol, Indole, Skatole (putrefaction products from the gut), and certain [[Steroid hormones]] (e.g., [[Estrogen]]). 

#### 3. Acetylation (Conjugation with Acetic Acid)
*   **Donor Molecule:** Acetyl-CoA.
*   **Enzyme:** Acetyl transferase (or N-acetyltransferase).
*   **Clinical Examples:** Sulfanilamide and [[Isoniazid]] (INH).
*   ***Clinical Pearl:*** Individuals display Genetic polymorphism for this enzyme, dividing them into **"slow acetylators"** (prone to drug toxicity, e.g., INH-induced neuropathy) and **"fast acetylators"** (clear drugs rapidly, requiring higher doses).

#### 4. Methylation
*   Although less common, it is crucial for modifying cellular metabolites and certain xenobiotics. 
*   **Donor Molecule:** [[S-adenosylmethionine]] (SAM or "active methionine").
*   **Enzyme:** Methyltransferase.
*   **Clinical Examples:** Detoxification of Nicotinamide and Pyridine. It is also used in the normal metabolism of [[Epinephrine]] and [[Histamine]].

#### 5. Conjugation with Amino Acids
**A. Glycine Conjugation:**
*   Conjugates with aromatic carboxylic acids.
*   **Clinical Examples:**
    *   [[Benzoic acid]] + Glycine $\rightarrow$ Hippuric acid (excreted in urine; forms the basis of the Hippuric acid test for liver function).
    *   [[Cholic acid]] + Glycine $\rightarrow$ Glycocholic acid (a primary Bile acid).

**B. Glutamine Conjugation:**
*   Important in humans and primates.
*   **Clinical Examples:** Phenylacetic acid + Glutamine $\rightarrow$ Phenylacetyl glutamine. 
    *   *Note:* This conjugate is responsible for the characteristic "mousy" odor of urine in patients with [[Phenylketonuria]] (PKU).

#### 6. Glutathione Conjugation
*   Provides a massive defense against highly toxic, electrophilic xenobiotics (e.g., epoxides, heavy metals, carcinogens). Without this, toxic compounds would covalently bind to [[DNA]], RNA, or cellular proteins causing severe cell death or mutations.
*   **Donor Molecule:** [[Glutathione]] (GSH).
*   **Enzyme:** Glutathione-S-transferase (highly concentrated in liver cytosol).
*   **Clinical Examples:** Detoxification of [[Acetaminophen]] (paracetamol) toxic metabolites.

#### 7. Cysteine Conjugation (Mercapturic Acid Formation)
*   Often linked with acetylation; aromatic compounds conjugate with L-cysteine and Acetic acid to form highly soluble Mercapturic acids.
*   **Clinical Examples:** Detoxification of Bromobenzene and Naphthalene. 

#### 8. Special Conjugation Reactions
*   **Thiosulfate:** Highly toxic [[Cyanide Poisoning|Cyanide]] is conjugated with Sodium thiosulfate to form non-toxic Thiocyanate. This is catalyzed by the enzyme Rhodanese.
*   **British Antilewisite (BAL):** [[Dimercaprol]] or BAL acts as a specialized conjugating/chelating agent that binds to heavy metals like [[Arsenic]], [[Mercury]], Gold, and [[Cadmium]], pulling them away from cellular sulfhydryl (-SH) groups and allowing their excretion.

---

### Summary Table of Phase II Conjugation

| Conjugation Type | Active Donor Molecule | Enzyme | Examples of Detoxified Substances |
| :--- | :--- | :--- | :--- |
| **Glucuronidation** | UDP-glucuronic acid | UDP-glucuronyl transferase | Bilirubin, Morphine, Chloramphenicol |
| **Sulfation** | PAPS (Active sulfate) | Sulfotransferase | Phenol, Steroids, Indole |
| **Acetylation** | Acetyl-CoA | Acetyl transferase | Isoniazid, Sulfanilamide |
| **Methylation** | S-adenosylmethionine (SAM) | Methyltransferase | Nicotinamide, Histamine |
| **Glycine** | [[Glycine]] | Acyl-CoA glycine transferase | Benzoic acid (to Hippuric acid) |
| **Glutathione** | Reduced Glutathione (GSH) | Glutathione-S-transferase | Epoxides, Electrophilic carcinogens |

---

### Mnemonic for Phase II Reactions

To remember the major Phase II Conjugation reactions, think of: **"My Great Aunt Sally Glugs Glutathione"**
*   **M** = **M**ethylation
*   **G** = **G**lucuronidation
*   **A** = **A**cetylation
*   **S** = **S**ulfation
*   **G** = **G**lycine (Amino acids)
*   **G** = **G**lutathione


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
