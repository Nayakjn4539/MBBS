---
status: pending
tags: []
subject: Physiology
topic: Gastric Secretion
up: 626
---

# Pyloric Glands

Pyloric glands are specialized tubular structures situated in the pyloric-antral region of the stomach. They constitute approximately the distal 20% of the gastric mucosa and are primarily responsible for mucosal protection and the hormonal regulation of gastric acid secretion.

#### Anatomical and Structural Features
*   **Location:** Confined to the gastric antrum and pylorus.
*   **Structure:** They share a structural resemblance with the [[oxyntic glands]] (found in the fundus and body of the stomach) but are histologically distinct due to their cellular composition.
*   **Key Distinctions:** Unlike oxyntic glands, pyloric glands contain almost no [[parietal cells]] (which secrete [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]]) and very few [[chief cells]] (which secrete pepsinogen). 

> [!warning] Diagram Alert
> Histological structure of a pyloric gland showing the distribution of mucous cells, G cells, and D cells in the gastric antrum

#### Cellular Composition and Secretions

| Cell Type | Primary Secretion(s) | Primary Function |
| :--- | :--- | :--- |
| **Mucous neck cells** | Mucus (thin), Pepsinogen (small amounts) | Lubricates chyme and protects the stomach wall from self-digestion by gastric enzymes. |
| **G cells** | [[Gastrin]] | Endocrine hormone that stimulates gastric acid secretion during the gastric phase of digestion. |
| **D cells** | [[Somatostatin]] | Paracrine hormone that inhibits the release of gastrin and gastric acid (autoregulation). |

#### Physiological Functions

*   **Mucosal Protection and Lubrication:**
    *   The mucous neck cells in the pyloric glands secrete an exceptionally large volume of thin, alkaline mucus. 
    *   This provides a crucial protective shell over the gastric epithelium, neutralizing localized acid and preventing excoriation and autodigestion of the antral mucosa by hydrochloric acid and active [[pepsin]].
    *   It lubricates the food mass, facilitating its smooth transport toward the pyloric sphincter.
*   **Hormonal Regulation of Acid Secretion:**
    *   **Stimulation:** The presence of peptides, amino acids, and gastric distension stimulates the G cells to release gastrin into the bloodstream. Gastrin subsequently travels via the systemic circulation to act on parietal cells and enterochromaffin-like cells (ECL cells) in the proximal stomach, vigorously driving the secretion of hydrochloric acid.
    *   **Inhibition (Negative Feedback):** When the luminal pH drops significantly (highly acidic), the D cells within the pyloric glands are stimulated to release somatostatin. Somatostatin directly inhibits the adjacent G cells, curbing further gastrin release and thereby preventing excessive stomach acidification.

> **Mnemonic:** 
> To remember the key cells of the pyloric glands, remember that the antrum has a **M**ighty **G**astric **D**efense: 
> **M**ucous cells
> **G** cells
> **D** cells

#### Clinical Significance and Applied Physiology

*   **Helicobacter pylori infection:** 
    *   The spiral bacterium H. pylori preferentially colonizes the antral mucosa where the pyloric glands reside. 
    *   This colonization causes local inflammation ([[gastritis]]) and specifically inhibits somatostatin secretion from the local D cells.
    *   The loss of inhibitory somatostatin unbrakes the G cells, leading to unchecked, elevated release of gastrin (hypergastrinemia).
    *   The resulting massive hypersecretion of hydrochloric acid is the primary pathophysiological driver in the formation of a [[Peptic Ulcer Disease|peptic ulcer]] (especially [[duodenal ulcers]]).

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
