---
status: pending
tags: []
subject: Physiology
topic: Lipid Metabolism And Transport
up: 737
---

# Brown Fat

### General Features of Brown Fat
Brown fat (or brown adipose tissue) is a highly specialized type of lipid tissue that makes up a small percentage of total body fat. It is primarily responsible for non-shivering thermogenesis (facultative thermogenesis).

*   **Morphology:** Unlike ordinary white fat cells (which contain a single large lipid droplet), brown fat cells are multilocular, containing **several small lipid droplets**. 
*   **Organelles:** The cells are densely packed with [[mitochondria]], which impart the characteristic "brown" color to the tissue.
*   **Innervation & Vascularity:** Brown fat depots are highly vascularized and possess an extensive sympathetic innervation that directly supplies both the fat cells and the surrounding blood vessels.
*   **Anatomical Distribution:** 
    *   Highly abundant in infants (neonates) to help maintain body temperature.
    *   In adults, it is retained in specific locations: between the scapulae, at the nape of the neck, and along the great vessels in the thorax and abdomen.

### Mechanism of Thermogenesis
The primary function of brown fat is the generation of heat rather than the storage of energy as [[adenosine triphosphate]] (ATP).

*   **Standard Mitochondrial Function:** In typical mitochondria, an inward proton conductance across the inner mitochondrial membrane drives the synthesis of ATP.
*   **The "Short-Circuit" Mechanism:** The mitochondria of brown fat contain a unique 32-kDa protein called uncoupling protein-1 (UCP1), also known as thermogenin.
*   **Heat Production:** UCP1 provides a secondary, "short-circuit" proton conductance pathway that bypasses ATP synthesis. As protons flow back into the mitochondrial matrix through UCP1, the energy of the proton gradient is uncoupled from ATP production and is instead dissipated directly as **heat**.
*   **Dissemination:** The extensive blood flow through brown fat acts as a radiator system, picking up the generated heat and disseminating it throughout the rest of the body.

> [!warning] Diagram Alert
> Flowchart demonstrating the electron transport chain in brown fat mitochondria, highlighting the proton gradient being diverted through UCP1 (thermogenin) to produce heat instead of ATP

### Regulation of Brown Fat Activity
The metabolic activity and heat production of brown fat are dynamically enhanced by exposure to cold and are tightly controlled by a synergistic interaction between the [[Autonomic Nervous System|sympathetic nervous system]] and [[thyroid hormones]].

1.  **Sympathetic Stimulation:** Exposure to cold stimulates sympathetic nerves, releasing [[catecholamines]] (such as [[norepinephrine]]).
2.  **Lipolysis & Enzyme Upregulation:** Catecholamines stimulate local [[lipolysis]] (providing fatty acids for oxidation) and upregulate the expression of the intracellular enzyme type 2 deiodinase (D2).
3.  **Local Thyroid Hormone Conversion:** D2 converts circulating, inactive [[thyroxine]] (T4) into the active [[triiodothyronine]] (T3) directly inside the brown fat cell.
4.  **Synergistic Amplification:** Intracellular T3 directly upregulates UCP1 expression and also upregulates [[adrenergic receptors]] on the cell surface. This creates a positive feedback loop that significantly enhances the tissue's responsiveness to catecholamines.

### Comparison: Brown Fat vs. White Fat

| Feature | Brown Fat | White Fat |
| :--- | :--- | :--- |
| **Primary Function** | Heat production (non-shivering thermogenesis) | Energy storage, insulation, endocrine function |
| **Lipid Droplet** | Multilocular (multiple small droplets) | Unilocular (single large droplet) |
| **Mitochondrial Density** | Very high (contains UCP1/thermogenin) | Low |
| **Sympathetic Innervation** | Extensive (to both blood vessels and adipocytes) | Sparse (mainly to blood vessels) |
| **Abundance** | Highest in neonates; localized in adults | Most abundant fat tissue throughout the body |

### Mnemonic for Brown Fat
Remember **BROWN**:
*   **B**abies (highly abundant in neonates)
*   **R**ich in mitochondria
*   **O**xidation is uncoupled (via UCP1/thermogenin)
*   **W**armth generation (non-shivering thermogenesis)
*   **N**eck and scapular distribution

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
