---
status: pending
tags: []
subject: Physiology
topic: Gastrointestinal Hormones
up: 617
---

# Peptide YY

### **Peptide YY (PYY)**

**Overview & Structure**
*   Peptide YY (PYY) is a regulatory gastrointestinal hormone involved in the short-term regulation of food intake and the modulation of gastrointestinal motility.
*   It derives its name from the fact that its amino acid sequence contains two adjacent tyrosine residues (the single-letter abbreviation for the amino acid tyrosine is "Y").

**Site of Secretion**
*   Synthesized and secreted by specialized enteroendocrine cells.
*   It is primarily localized in the mucosa of the terminal ileum and the colon.
*   It is also released from the jejunum.

**Stimulus for Release**
*   Peptide YY is released into the bloodstream in response to the presence of unabsorbed nutrients in the gastrointestinal lumen.
*   The primary chemical trigger for its release is the presence of [[lipids]] (fat) in the distal small intestine.

> [!warning] Diagram Alert
> Flowchart illustrating the release of Peptide YY from the terminal ileum in response to luminal fat, and its subsequent inhibitory actions on the stomach, intestinal epithelium, and the central nervous system.

**Physiological Functions**
Peptide YY functions as a generalized inhibitory hormone for the upper digestive tract while signaling fullness to the brain. This ensures maximal nutrient absorption and prevents overeating.

*   **The "Ileal Brake" Effect:** Peptide YY acts as a potent ileal brake. When a high-fat meal exceeds the absorptive capacity of the proximal gut and reaches the terminal ileum, PYY is released to reduce the propulsion of intestinal contents. By limiting luminal fluidity and distention-induced motility, PYY provides more time for the meal to be retained, fully digested, and absorbed in the small intestine.
*   **Gastrointestinal Motility:** It markedly decreases [[gastric emptying]] and inhibits intestinal propulsive motility.
*   **Gastrointestinal Secretion:** It inhibits gastric acid secretion. Additionally, it reduces chloride secretion (Cl⁻) and subsequent fluid secretion by intestinal epithelial cells.
*   **Appetite Regulation:** PYY acts centrally on the brain as a potent satiety signal. Exogenous administration of Peptide YY has been shown to successfully inhibit food intake and suppress appetite in both lean and obese humans, making it an important factor in [[Adipocyte Differentiation|energy homeostasis]] and a potential target for weight control therapies.

### **Summary of Peptide YY Actions**

| Target Organ / System | Physiological Action |
| :--- | :--- |
| **Stomach** | Decreases gastric emptying; Inhibits gastric acid secretion |
| **Small Intestine** | Decreases intestinal propulsive motility; Slows transit time |
| **Intestinal Epithelium** | Reduces chloride secretion and fluid secretion |
| **[[Central Nervous System]]** | Promotes satiety; Suppresses food intake |

**Mnemonic for Peptide YY**
**"PYY puts the breaks on your PIE!"**
*   **P** - **P**ropulsive motility decreases
*   **Y** - **Y**earning for food decreases (promotes satiety)
*   **Y** - **Y**ields more time for absorption (the ileal brake)
*   **PIE** - **P**ancreatic and gastric secretions are inhibited; **I**leal **E**nteroendocrine cell origin.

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
