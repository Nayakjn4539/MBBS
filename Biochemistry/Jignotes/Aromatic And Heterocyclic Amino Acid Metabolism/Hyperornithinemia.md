---
status: pending
tags: []
  [
    Hyperornithinemia,
    HHH_Syndrome,
    Gyrate_Atrophy,
    Urea_Cycle_Disorders,
    Ornithine_Metabolism,
    Mitochondrial_Ornithine_Permease,
    Ornithine_Aminotransferase,
  ]
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 532
---

# Hyperornithinemia

Hyperornithinemia refers to an abnormal elevation of the amino acid ornithine in the blood. It primarily arises from two distinct inborn errors of metabolism: **[[Hyperornithinemia-Hyperammonemia-Homocitrullinuria syndrome]] (HHH syndrome)** and **Gyrate atrophy of the choroid and retina**.

> [!warning] Diagram Alert
> flowchart showing normal ornithine metabolism, transport into mitochondria via ORNT1, and its transamination via ornithine delta-aminotransferase

---

#### 1. Hyperornithinemia-Hyperammonemia-Homocitrullinuria (HHH) Syndrome

This is a rare autosomal recessive disorder that disrupts the [[Urea Cycle|urea cycle]] due to a defect in the mitochondrial transport of ornithine.

- **Defective Gene:** Mutation in the **ORNT1 gene**.
- **Defective Protein:** **Mitochondrial ornithine permease** (also known as the ornithine-citrulline antiporter), which is responsible for importing ornithine from the cytoplasm into the [[mitochondria]] in exchange for citrulline.
- **Pathophysiology:**
  - **Hyperornithinemia:** Because ornithine cannot enter the mitochondria, it accumulates in the cytoplasm and spills into the blood.
  - **Hyperammonemia:** The lack of mitochondrial ornithine deprives the urea cycle of its acceptor molecule for carbamoyl phosphate. This disrupts the urea cycle, leading to toxic accumulation of ammonia.
  - **Homocitrullinuria:** Since carbamoyl phosphate cannot combine with ornithine, the accumulating mitochondrial carbamoyl phosphate aberrantly carbamoylates [[lysine]] instead. This abnormal reaction forms **homocitrulline**, which is then excreted in the urine.
- **Clinical Features:**
  - Typically presents in neonates or infancy.
  - Feeding difficulties, vomiting, and lethargy.
  - Spastic diplegia (often with a scissoring gait) and choreoathetotic movements.
  - Seizures, encephalopathy, and progressive intellectual disability due to ammonia toxicity.
  - Episodes of [[respiratory alkalosis]] driven by hyperventilation (secondary to encephalopathy).
- **Treatment and Management:**
  - Dietary protein restriction to limit ammonia production.
  - **[[Arginine]]** or **Citrulline** supplementation (to bypass the block and keep the downstream urea cycle running).
  - Nitrogen scavengers like **sodium benzoate** or **phenylbutyrate** to help excrete waste nitrogen.

> **Mnemonic for HHH Syndrome:**
> **H**elp! **H**ere's **H**omocitrulline!
> **H**igh Ornithine (stuck outside)
> **H**igh Ammonia (cycle backed up)
> **H**omocitrulline in urine (Lysine took Ornithine's job)

---

#### 2. Gyrate Atrophy of the Choroid and Retina

This is another autosomal recessive disorder causing hyperornithinemia, but unlike HHH syndrome, it does _not_ involve hyperammonemia or urea cycle dysfunction. Instead, it is a defect in the catabolic pathway of ornithine.

- **Defective Enzyme:** **Ornithine Î´-aminotransferase** (also known as ornithine transaminase).
- **Pathophysiology:**
  - Normally, ornithine Î´-aminotransferase (using **pyridoxal phosphate** / [[Vitamin B6]] as a coenzyme) converts ornithine to **glutamate-Î³-semialdehyde**, which is eventually converted to glutamate or [[proline]].
  - Deficiency of this enzyme halts ornithine degradation, causing massive accumulation of plasma and urinary ornithine.
  - Ammonia levels remain completely normal because the urea cycle transport mechanisms are perfectly intact.
- **Clinical Features:**
  - Progressive bilateral loss of vision.
  - Night blindness (nyctalopia) starting in late childhood.
  - Well-demarcated circular patches of chorioretinal degeneration (the classic **gyrate atrophy**).
  - Early-onset posterior subcapsular cataracts.
  - Mild muscle weakness or atrophy may occasionally be seen.
- **Treatment and Management:**
  - An **arginine-restricted diet** (since arginine is a major metabolic source of ornithine via arginase).
  - Supplementation with high doses of **pyridoxine** (Vitamin B6), as some mutant forms of the enzyme are responsive to high levels of the pyridoxal phosphate cofactor.

---

#### Summary Comparison Table

| Feature                | HHH Syndrome                                      | Gyrate Atrophy                                                                                   |
| :--------------------- | :------------------------------------------------ | :----------------------------------------------------------------------------------------------- |
| **Primary Defect**     | Mitochondrial ornithine permease (`ORNT1 gene`)   | Ornithine Î´-aminotransferase                                                                    |
| **Metabolic Impact**   | Urea cycle disruption, transport failure          | Ornithine catabolism failure                                                                     |
| **Blood Ammonia**      | Elevated ([[Hyperammonemia]])                     | Normal                                                                                           |
| **Urine Findings**     | Homocitrulline present                            | Massive ornithine, no homocitrulline                                                             |
| **Key Clinical Signs** | Encephalopathy, spastic diplegia, seizures        | Vision loss, [[Retinitis Pigmentosa and Night Blindness\|night blindness]], retinal degeneration |
| **Primary Treatment**  | Protein restriction, ammonia scavengers, arginine | Arginine-restricted diet, pyridoxine (Vitamin B6)                                                |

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
