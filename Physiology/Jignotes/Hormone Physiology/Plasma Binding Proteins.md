---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 811
---

# Plasma Binding Proteins

### Plasma Binding Proteins in Hormone Physiology

**Definition:** Plasma binding proteins are specialized circulating carrier molecules, primarily synthesized by the liver, that reversibly bind to specific hormones. While [[peptide hormones]] and [[catecholamines]] are water-soluble and generally circulate freely, lipophilic hormones such as [[steroid hormones]] and [[thyroid hormones]] require these proteins to be transported effectively through the aqueous environment of the [[Blood|blood plasma]].

> [!warning] Diagram Alert
> flowchart showing the dynamic equilibrium in a blood vessel between a free hormone, a plasma binding protein, and the hormone-protein complex, demonstrating that only the free hormone is capable of exiting the capillary to bind to target tissue receptors

### The "Free vs. Bound" Concept
The total concentration of a hormone in the blood is divided into two distinct fractions:
*   **Bound Hormone (Inactive):** Makes up the vast majority of circulating lipophilic hormones. Because of the large size of the protein-hormone complex, they cannot diffuse through capillary walls, are unable to bind to intracellular receptors, and remain temporarily biologically inactive.
*   **Free Hormone (Active):** Constitutes a very small fraction (often 1-10%) of the total hormone concentration. This is the biologically active form that diffuses into target cells to exert physiological effects and is the fraction monitored by [[negative feedback mechanisms]].

### Physiological Functions of Binding Proteins
*   **Increase Solubility:** They enhance the transport capacity of highly hydrophobic molecules (like [[cortisol]], [[testosterone]], and [[thyroxine]]) within the watery blood plasma.
*   **Circulating Reservoir:** They act as a buffer to continuously replenish the free hormone pool as it is taken up by target tissues or degraded, preventing rapid and erratic fluctuations in active hormone levels.
*   **Prolong Half-life:** By binding to hormones, they protect them from rapid renal filtration and hepatic degradation, thereby markedly increasing their functional lifespan in the circulation.

### Major Types of Plasma Binding Proteins
These proteins can be broadly classified into specific (high affinity, low capacity) and non-specific (low affinity, high capacity) carriers.

| Binding Protein | Type | Principal Hormones Bound | Source |
| :--- | :--- | :--- | :--- |
| **[[Thyroxine-binding globulin]] (TBG)** | Specific | Thyroxine (T4), [[Triiodothyronine]] (T3) | Liver |
| **Corticosteroid-binding globulin (CBG / Transcortin)** | Specific | Cortisol, [[Progesterone]] | Liver |
| **Sex hormone-binding globulin (SHBG / GBG)** | Specific | Testosterone, [[Estrogen]] | Liver |
| **Transthyretin (Thyroxine-binding prealbumin)** | Specific | Thyroxine (T4) | Liver |
| **[[Albumin]]** | Non-specific | All steroid hormones, thyroid hormones | Liver |

*Note: As an example of distribution, estrogen circulates roughly 2% in the free form, 60% bound to albumin, and 38% bound to sex hormone-binding globulin. Progesterone circulates roughly 2% free, 80% bound to albumin, and 18% bound to corticosteroid-binding globulin.*

### Clinical and Applied Physiology
*   **[[Chronic Liver Disease|Liver Disease]]:** Because the liver is the primary site of synthesis for these carrier proteins, severe hepatic failure leads to decreased production of binding proteins. Consequently, the *total* hormone level in blood panels decreases, but normal endocrine feedback loops adjust the secretion rate to maintain a normal, healthy concentration of the active free hormone.
*   **Pregnancy and Estrogen Therapy:** High levels of estrogen during pregnancy or from oral contraceptives stimulate the liver to increase the synthesis of plasma binding proteins like thyroxine-binding globulin. This leads to a massive increase in *total* circulating hormone levels; however, the *free* (active) hormone levels remain functionally normal due to compensatory feedback mechanisms.
*   **Pharmacological Displacement:** Certain drugs can compete with hormones for binding sites on non-specific [[plasma proteins]] like albumin. This displacement temporarily increases the free hormone concentration, potentially leading to transient hormonal hyperactivity or increased metabolic clearance.

**Mnemonic:**
To easily remember the three major specific, high-affinity binding proteins, think of the phrase **C-T-S (Cats Transport Steroids)**:
*   **C** - Corticosteroid-binding globulin
*   **T** - Thyroxine-binding globulin
*   **S** - Sex hormone-binding globulin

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
