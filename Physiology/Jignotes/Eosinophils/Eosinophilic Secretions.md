---
status: pending
tags: []
subject: Physiology
topic: Eosinophils
up: 451
---

# Eosinophilic Secretions

### Classification of Eosinophilic Secretions

Eosinophils secrete a variety of chemical mediators that participate in immune responses, [[inflammatory reactions]], and the killing of parasites. These secretions are broadly divided into three major categories based on their origin and chemical nature:
1. **Granule-derived chemicals**
2. **[[Cytokines]]**
3. **Lipid-derived chemicals**

> [!warning] Diagram Alert
> schematic representation of an eosinophil highlighting the release of granule derived proteins cytokines and lipid mediators

---

### 1. Granule-Derived Chemicals

The granules of eosinophils are densely packed with highly basic proteins and enzymes that mediate tissue damage, parasite killing, and localized inflammation. 

#### Major Granular Proteins and Enzymes

| Chemical | Unique Features & Key Functions |
| :--- | :--- |
| **Major basic protein (MBP)** | A primary constituent of the core of eosinophil granules; involved in killing parasites and triggering histamine release. |
| **Eosinophil cationic protein (ECP)** | A highly toxic protein that contributes to tissue damage and the destruction of parasites. |
| **Eosinophil peroxidase (EP)** | Highly toxic to adult parasites and pulmonary tissue. Its toxicity significantly increases when combined with [[Hydrogen Peroxide as Disinfectant\|hydrogen peroxide]] (H2O2). |
| **Eosinophil-derived neurotoxin (EDN)** | A glycosylated protein with striking ribonuclease activity. It is specifically toxic to neural tissue but is *not* toxic against nonneural tissue of parasites. |
| **Lysophospholipase** | Constitutes approximately 10% of total eosinophil proteins; plays a major role in regulating lipid-mediated inflammation. |

#### Other Granular Enzymes
These enzymes actively take part in eosinophil-mediated inflammatory reactions and the targeted killing of helminthic infections:
*   **Phospholipase D**
*   **Arylsulphatase**
*   **[[Acid phosphatase]]**
*   **[[Catalase]]**
*   **Histaminase**
*   **Hexoseaminidase**

> **Mnemonic:** To remember the four most critical eosinophil-specific granular proteins, remember: **M**any **E**osinophils **E**mit **E**nzymes.
> *   **M** = Major basic protein
> *   **E** = Eosinophil cationic protein
> *   **E** = Eosinophil peroxidase
> *   **E** = Eosinophil-derived neurotoxin

---

### 2. Cytokines

Cytokines secreted by eosinophils may or may not be stored in the granules. They are primarily synthesized outside the granules and then stored within them until degranulation. They are crucial for intercellular communication, autocrine regulation, and tissue remodeling.

#### Key Cytokines Secreted

| Cytokine | Physiological Role |
| :--- | :--- |
| **[[Interleukins]]** (IL-1 to IL-6, IL-8, IL-12) | **IL-3** and **IL-5** act in an autocrine fashion as an eosinophil growth factor. |
| **Granulocyte-macrophage colony-stimulating factor (GM-CSF)** | Functions locally as an autocrine eosinophil growth factor to sustain cell survival. |
| **Macrophage inhibition factor (MIF)** | Plays an essential role in the genesis of adult respiratory distress syndrome (ARDS). |
| **Transforming growth factors (TGF-α and TGF-β)** | Play major roles in [[fibrosis]] and promote [[Wound Healing and Tissue repair\|wound healing]]. |
| **Tumor necrosis factor-alpha (TNF-α)** | A highly pro-inflammatory cytokine amplifying local tissue inflammation. |

---

### 3. Lipid-Derived Chemicals

Unlike pre-formed granule contents, lipid-derived chemicals are rapidly synthesized from membrane phospholipids upon eosinophil activation.

#### Important Lipid Mediators

| Lipid Mediator | Function/Category |
| :--- | :--- |
| **Leukotriene C** | A potent bronchoconstrictor and pro-inflammatory eicosanoid. |
| **[[Platelet activating factor]] (PAF)** | Activates [[platelets]] and significantly boosts vascular permeability and chemotaxis. |
| **[[Prostaglandins]] (PGE1 and PGE2)** | Mediate localized vasodilation and inflammatory pain. |
| **Thromboxane B2** | A vasoactive lipid mediator involved in [[Platelets\|platelet aggregation]] and vascular tone. |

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
