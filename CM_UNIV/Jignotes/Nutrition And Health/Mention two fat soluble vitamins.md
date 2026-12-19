---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 403
---

# Mention two fat soluble vitamins

### Fat-Soluble Vitamins

Vitamins are broadly classified into water-soluble and fat-soluble categories. The fat-soluble vitamins require fats for their absorption and transport in the body, and they include **Vitamins A, D, E, and K**. 

**Mnemonic to remember Fat-Soluble Vitamins:**
**KEDA** (Think of a "Fat ***Keda***" - meaning a fat insect in Hindi, or "***K***ids ***E***at ***D***airy ***A***lways" associating fat-rich dairy with these vitamins).
*   **K** - Vitamin K
*   **E** - Vitamin E
*   **D** - Vitamin D
*   **A** - Vitamin A

Here is a detailed examination of two major fat-soluble vitamins: **Vitamin A** and **Vitamin D**.

---

### 1. Vitamin A 
Vitamin A encompasses both a pre-formed vitamin (*Retinol*) found in animal sources and a pro-vitamin (*Beta-carotene*) found in plant sources.

*   **Active Forms:** Retinol, Retinal, and Retinoic acid.
*   **Functions:** 
    *   *Vision:* Indispensable for normal vision, specifically dark adaptation. It produces retinal pigments required to see in dim light.
    *   *Epithelial Integrity:* Maintains the structural integrity and functioning of the epithelial linings in the respiratory, intestinal, and urinary tracts.
    *   *Immunity:* Acts as an anti-infective agent, protecting against respiratory and gastrointestinal infections.
*   **Dietary Sources:**
    *   *Animal:* Fish liver oils (richest natural source), liver, eggs, butter, whole milk, and cheese.
    *   *Plant:* Green leafy vegetables (spinach, amaranth), yellow/orange fruits (papaya, mango), and roots like carrots.
*   **Deficiency Manifestations (Xerophthalmia):**
    *   *Night Blindness:* Inability to see in dim light (first clinical symptom).
    *   *Conjunctival Xerosis:* First clinical sign; conjunctiva becomes dry, muddy, and wrinkled, appearing like "sand banks at receding tide".
    *   *Bitot's Spots:* Triangular, pearly-white, foamy patches on the bulbar conjunctiva.
    *   *Corneal Xerosis & Keratomalacia:* Softening and liquefaction of the cornea, leading to permanent blindness (a grave medical emergency).

**Clinical Relevance:** 
Under the National Programme for Prevention of Nutritional Blindness, a massive dose of **200,000 IU** (110 mg of retinol palmitate) is administered orally every 6 months to preschool children (1 to 6 years of age) to build up liver stores and prevent xerophthalmia.

---

### 2. Vitamin D (Calciferol)
Vitamin D is a unique fat-soluble vitamin because it functions more like a *kidney hormone* and can be synthesized directly by the human body. 

*   **Active Forms:** Ergocalciferol ($D_2$) and Cholecalciferol ($D_3$). The most metabolically active form is *1,25-dihydroxycholecalciferol (Calcitriol)*.
*   **Functions:**
    *   *Intestine:* Promotes the intestinal absorption of calcium and phosphorus.
    *   *Bone:* Stimulates normal bone formation and mineralization.
    *   *Kidney:* Increases the tubular reabsorption of phosphate.
*   **Sources:**
    *   *Sunlight:* Synthesized in the skin by the action of ultraviolet (UV) rays on *7-dehydrocholesterol*.
    *   *Dietary:* Found only in foods of animal origin (liver, egg yolk, butter, cheese, fish fat, and fish liver oils).
*   **Deficiency Manifestations:**
    *   *Rickets (in children):* Characterized by poor calcification of growing bones leading to bowed/curved legs, pigeon chest, Harrison's sulcus, and rickety rosary. Milestones like walking and teething are delayed.
    *   *Osteomalacia (in adults):* Bone thinning and fragility, seen mostly in women during pregnancy and lactation due to increased calcium demands.

**Clinical Relevance:**
Prolonged over-dosage of Vitamin D leads to **Hypervitaminosis D**, causing hypercalcemia, which can damage kidney tubules, cause proteinuria, and eventually lead to *metastatic calcification* of soft tissues.

---

### Summary Table: Vitamin A vs. Vitamin D

| Feature | Vitamin A (Retinol) | Vitamin D (Calciferol) |
| :--- | :--- | :--- |
| **Primary Function** | Dark adaptation, maintaining epithelial integrity, immunity | Calcium/phosphorus absorption, bone mineralization |
| **Richest Source** | Fish liver oils (Halibut/Cod), dark green leafy vegetables | Sunlight exposure (UV rays), Fish liver oils |
| **Deficiency Disease** | Xerophthalmia (Night blindness, Bitot's spots) | Rickets (Children), Osteomalacia (Adults) |
| **Storage Site** | Liver (as retinyl palmitate) | Fat depots and Liver |

> [!warning] Diagram Alert
> Flowchart illustrating the bio-chemical pathway of Vitamin D synthesis, starting from 7-dehydrocholesterol in the skin, activated by UV light (290-312 nm) to form Cholecalciferol, followed by its conversions in the liver and kidney to its metabolically active form.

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
