---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 872
---

# Sodium-Iodide Symporter

### Sodium-Iodide Symporter (NIS)

The Sodium-Iodide Symporter (commonly referred to as **NIS**) is a highly specialized transmembrane protein essential for thyroid hormone synthesis. It is responsible for the crucial first step of bringing iodide from the bloodstream into the thyroid gland to be used in the formation of [[thyroxine]] (T4) and [[triiodothyronine]] (T3).

> [!warning] Diagram Alert
> A schematic of a thyroid follicular cell showing the basolateral NIS (Na+/I- symporter) bringing in Na+ and I-, the Na+-K+ ATPase maintaining the gradient, and the apical Pendrin transporter moving I- into the colloid lumen

#### Location
*   **Primary Site:** Positioned exclusively on the **basolateral plasma membrane** of thyroid follicular cells (thyrocytes). 
*   **Extrathyroidal Expression:** The NIS is also expressed in several non-thyroid tissues, although its physiological significance in these areas is largely obscure. These include:
    *   [[Salivary glands]]
    *   Gastric mucosa
    *   [[Placenta Functions|Placenta]]
    *   Mammary glands
    *   Choroid plexus
    *   [[Ciliary body]] of the eye
    *   Certain cancers derived from these tissues

#### Mechanism of Action: [[Iodide Trapping]]
The process by which the NIS concentrates iodide inside the thyroid cell is called **iodide trapping**.
*   **Transport Type:** [[Secondary active transport]]. 
*   **Ion Stoichiometry:** The symporter moves **2 Na+ ions** down their concentration gradient alongside **1 I- ion** moving against its concentration and electrical gradient.
*   **Gradient Maintenance:** The intracellular resting membrane potential (RMP) of a thyroid cell is -50 mV, making the interior negatively charged. Because iodide is also negatively charged, it must be forcefully pumped *against* an electrical gradient. The energy for this process relies heavily on the Na+-K+ pump (Na+-K+ ATPase) located on the same basolateral membrane, which continuously pumps Na+ out of the cell to maintain the steep inward Na+ driving force.

#### Regulation of the NIS
*   **Stimulation by [[Thyroid-Stimulating Hormone|TSH]]:** Thyroid-stimulating hormone (TSH) is the primary positive regulator of the NIS.
    *   TSH induces both the genetic expression of the NIS and its physical retention in the basolateral membrane, facilitating sustained iodide uptake.
*   **Autoregulation:** When intracellular iodide reaches highly elevated levels, it exerts an autoregulatory block on further iodide trapping.

#### Inhibitors of the NIS
The NIS can be blocked by various monovalent anions that possess a similar size and charge to iodide. These agents act as competitive inhibitors at the NIS binding site. 
*   **Perchlorate (ClO4-)**
*   **Thiocyanate (SCN-)**
*   **Pertechnetate (TcO4-)**

*Mnemonic:* To remember the competitive inhibitors of the NIS, remember **P-T-P** stops the pump! 
**P**erchlorate, **T**hiocyanate, **P**ertechnetate.

#### Clinical & Diagnostic Significance
*   **Thyroid Scans (Nuclear Imaging):** Because the NIS actively transports related isotopes, clinicians can image the thyroid using radioactive tracers like **123I**, **131I**, or the iodine-mimic **pertechnetate (99mTc)**. These scans help visualize the size, shape, and functional heterogeneities (e.g., distinguishing functional "hot" thyroid nodules from non-functional "cold" thyroid nodules).
*   **Radioablation Therapy:** The ability of the NIS to concentrate radioactive iodine inside cells is therapeutically exploited to selectively destroy hyperactive thyroid tissue (e.g., in [[Graves Disease|Graves' disease]]) or to ablate residual thyroid cancers. Because extrathyroidal cancers sometimes express NIS, radioisotopes can also be used to target them.
*   **Diagnostic Testing for Organification Defect:** If iodide is transported into the cell via the NIS but cannot be bound to [[thyroglobulin]] (a process called organification), administration of an NIS inhibitor (like perchlorate) will cause a rapid washout or release of trapped iodide from the gland.

#### Comparison: NIS vs. Pendrin
It is vital to distinguish between the two primary transporters of iodide in the thyroid follicular cells:

| Feature | Sodium-Iodide Symporter (NIS) | [[Pendrin]] |
| :--- | :--- | :--- |
| **Cellular Location** | Basolateral membrane (facing blood) | Apical membrane (facing colloid) |
| **Transport Mechanism** | Secondary active transport (Symport) | Ion exchange (Antiport) |
| **Ions Moved** | Na+ and I- (into the cell) | Cl- (into cell) and I- (out to colloid) |
| **Role in Synthesis** | Iodide trapping (uptake from plasma) | Delivery of iodide to colloid for organification |
| **Associated Pathology** | Reduced response to TSH if dysfunctional | Pendred syndrome (sensorineural hearing loss and goiter) |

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
