---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 274
---
# Development of Pituitary Gland

### Embryological Origin of the Pituitary Gland

The [[pituitary gland]] (or hypophysis cerebri) has a distinct dual embryological origin. It develops from two completely different structures that eventually approximate and fuse:
1. **Surface ectoderm**: Gives rise to the [[adenohypophysis]] (anterior pituitary).
2. **Neuroectoderm**: Gives rise to the [[neurohypophysis]] (posterior pituitary).

***Mnemonic to remember origins:***
* **A-R-T**: **A**denohypophysis originates from **R**athke’s pouch derived from the **T**hroat (roof of the primitive mouth).
* **N-I-D**: **N**eurohypophysis originates from the **I**nfundibulum derived from the **D**iencephalon.

> [!warning] Diagram Alert
> Sagittal section of the embryonic head demonstrating the upward growth of Rathke's pouch from the stomodeum meeting the downward infundibular growth from the diencephalon

---

### Development of the Adenohypophysis (Anterior Lobe)

The anterior portion of the gland develops from an upward ectodermal diverticulum called **Rathke's pouch**.

*   **Origin:** The ectodermal roof of the stomodeum (primitive oral cavity), located just anterior to the buccopharyngeal membrane.
*   **Timeline:** 
    *   **3rd week:** Rathke's pouch first appears and begins to project dorsally toward the floor of the [[diencephalon]].
    *   **2nd month (8th week):** The base of the pouch constricts, losing its connection with the oral cavity.
*   **Derivatives of Rathke's Pouch:**
    *   **Pars anterior (Pars distalis):** Formed by the extensive proliferation of the anterior wall of the pouch.
    *   **Pars intermedia:** Formed by the posterior wall of the pouch, which remains relatively thin.
    *   **Intraglandular cleft:** The original central cavity of Rathke's pouch that persists between the pars anterior and pars intermedia.
    *   **Pars tuberalis:** Formed by a cellular extension from the anterior part that grows upward to wrap around the infundibular stalk.

---

### Development of the Neurohypophysis (Posterior Lobe)

The posterior portion of the gland develops as a direct downward extension of the brain.

*   **Origin:** A neuroectodermal downgrowth from the floor of the [[third ventricle]] (specifically, the diencephalon).
*   **Timeline:** The infundibular process begins to develop during the 6th week of intrauterine life.
*   **Process and Derivatives:**
    *   The downgrowth maintains a permanent neural connection with the [[hypothalamus]].
    *   It differentiates into the **pars nervosa** (posterior lobe) and the **infundibular stalk**.
    *   Because it is derived from neuroectoderm, it does not contain true glandular cells. Instead, it is composed of specialized neuroglial cells called **pituicytes** and the axonal endings of neurosecretory neurons originating from the supraoptic nucleus and paraventricular nucleus.

---

### Molecular Regulation

The highly coordinated development, orientation, and differentiation of the anterior and posterior lobes are tightly governed by a specific pattern of transcription and growth factors. 
*   Mutations involving the Wnt/beta-catenin signaling pathway are known to cause defective development and are implicated in the pathogenesis of pituitary tumors.

---

### Clinical Anatomy & Developmental Anomalies

*   **Craniopharyngioma:** A benign but locally aggressive brain tumor arising from epithelial remnants of Rathke's pouch located along the original craniopharyngeal canal track. It frequently presents with signs of raised intracranial pressure and visual disturbances (bitemporal hemianopia) due to compression of the optic chiasma.
*   **Pharyngeal hypophysis:** The presence of accessory or ectopic anterior lobe tissue in the roof of the [[nasopharynx]] or within the [[sphenoid bone]], formed by cells left behind during the upward migration of Rathke's pouch.
*   **Pituitary agenesis / Hypoplasia:** Rare congenital anomalies where the pituitary gland completely fails to form or remains severely underdeveloped, leading to profound hormonal deficiencies.

---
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
