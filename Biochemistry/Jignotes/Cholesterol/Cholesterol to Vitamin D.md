---
status: pending
tags: []
subject: Biochemistry
topic: Cholesterol
up: 395
---
# Cholesterol to Vitamin D

### Conversion of Cholesterol to Vitamin D

The biosynthesis of [[Vitamin D]] from cholesterol is a multi-organ process that involves the skin, the liver, and the kidneys. While Vitamin D3 (also known as [[cholecalciferol]]) is technically not a sterol, it is directly derived from the cholesterol precursor 7-dehydrocholesterol in humans.

> [!warning] Diagram Alert
> Flowchart illustrating the multi-organ conversion of 7-dehydrocholesterol to active Calcitriol, including the skin, liver, and kidney phases

#### 1. Photochemical Phase (In the Skin)
*   **Precursor:** The pathway begins with 7-dehydrocholesterol, which is also referred to as provitamin D3.
*   **Activation:** This precursor is located in the stratum corneum of the [[epidermis]] of the skin.
*   **Conversion:** Upon exposure to sunlight, specifically UV-B radiation in the wavelength range of 290 to 315 nm, 7-dehydrocholesterol undergoes a non-enzymatic, photochemical conversion. 
*   **Product:** The resulting product is cholecalciferol (Vitamin D3). 

#### 2. First Hydroxylation (In the Liver)
*   **Transport:** Cholecalciferol enters the circulation and is transported to the liver.
*   **Enzymatic Reaction:** In the liver, the enzyme 25-hydroxylase (also known as calciol 25-hydroxylase) adds a hydroxyl group at the 25th carbon position.
*   **Product:** This single step converts cholecalciferol into 25-hydroxycholecalciferol, which is commonly referred to as calcidiol.
*   *Note:* Calcidiol is the major circulating and storage form of the vitamin, and serum 25-hydroxy vitamin D levels are used to assess a patient's Vitamin D status.

#### 3. Second Hydroxylation (In the Kidney)
*   **Transport:** Calcidiol travels through the bloodstream to the kidneys.
*   **Enzymatic Reaction:** In the renal tubules, the enzyme 1-alpha-hydroxylase (or calcidiol 1-hydroxylase) adds a second hydroxyl group at the 1st carbon position.
*   **Product:** This final step yields [[1,25-dihydroxycholecalciferol]] (also known as 1,25 DHCC or [[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]]).
*   *Note:* Calcitriol is the biologically active, hormone form of Vitamin D responsible for [[calcium homeostasis]] and other physiologic functions.

---

### Summary of Intermediates and Enzymes

| Stage/Organ | Precursor Molecule | Catalyst / Enzyme | Product Formed | Alternate Name |
| :--- | :--- | :--- | :--- | :--- |
| **Skin** | 7-dehydrocholesterol | UV-B radiation (290-315 nm) | Cholecalciferol | Vitamin D3 |
| **Liver** | Cholecalciferol | 25-hydroxylase | 25-hydroxycholecalciferol | Calcidiol |
| **Kidney** | 25-hydroxycholecalciferol | 1-alpha-hydroxylase | 1,25-dihydroxycholecalciferol | Calcitriol |

---

### Clinical and Biomedical Significance
*   **Aging:** The concentration of 7-dehydrocholesterol in the skin naturally decreases in older adults, which increases the risk of [[Vitamin D#Vitamin D Deficiency|Vitamin D deficiency]] in the elderly population.
*   **Renal Failure:** Patients with chronic kidney disease may fail to complete the final hydroxylation step due to damaged renal tissue or lack of 1-alpha-hydroxylase, leading to a functional deficiency of active calcitriol.
*   **Immunomodulation:** Under certain conditions, [[macrophages]] activated by pathogens can also express the hydroxylase enzyme (CYP27B) to produce 1,25-dihydroxyvitamin D locally, which stimulates the synthesis of antimicrobial peptides like cathelicidin.
*   **Dietary Variations:** While Vitamin D3 comes from animal sources and endogenous synthesis, Vitamin D2 (ergocalciferol) is derived from plants and fungi (from [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]]). Both D2 and D3 must undergo the exact same two-step hydroxylation (in the liver and kidneys) to become active.

> **Mnemonic to remember the sequence of organs in Vitamin D synthesis:**
> **S**ome **L**ike **K**idneys 
> **S**kin ➔ **L**iver ➔ **K**idney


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
