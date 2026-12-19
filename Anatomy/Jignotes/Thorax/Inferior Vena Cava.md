---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 460
---

# Inferior Vena Cava

### Course and Anatomical Relations

The inferior vena cava (IVC) is the largest vein in the human body, responsible for returning deoxygenated blood from the lower limbs, pelvis, and abdomen back to the [[heart]]. 

*   **Formation:** It is formed by the union of the right and left common iliac veins on the right side of the body of the L5 vertebra.
*   **Ascending Course:** It ascends through the posterior abdominal wall, lying anterior to the vertebral column and immediately to the right of the [[abdominal aorta]]. Along its path, it grooves the posterior surface of the [[liver]].
*   **Termination:** It empties into the lower and posterior smooth part of the [[right atrium]] of the heart. 

> [!warning] Diagram Alert
> Course of the inferior vena cava showing its formation at L5, ascent alongside the abdominal aorta, passage through the diaphragm at T8, and termination in the right atrium

### Thoracic Segment and Diaphragmatic Opening

Although predominantly an abdominal vessel, the inferior vena cava possesses a critically important, albeit very short, thoracic segment.

*   **Diaphragmatic Hiatus (Caval Opening):** The IVC enters the thoracic cavity by piercing the central tendon of the [[diaphragm]] at the level of the T8 vertebra.
*   **Structures passing through the Caval Opening:** The opening transmits the inferior vena cava and branches of the right phrenic nerve.
*   **Respiratory Physiology:** Because the caval opening is located within the rigid central tendon, the descent and contraction of the diaphragm during inspiration actually *dilates* the opening. This widening actively facilitates increased venous return to the heart against gravity.
*   **Pericardial and Atrial Relations:** Upon entering the thorax, the IVC is almost immediately enveloped by the [[fibrous pericardium]] and [[serous pericardium]]. It shares a common visceral enclosement with the [[superior vena cava]] and the [[pulmonary veins]]. 
*   **Valves:** While large veins like the inferior vena cava and superior vena cava generally lack true valves along their tubular course, the entry point of the IVC into the right atrium is guarded by a rudimentary fold known as the valve of inferior vena cava (Eustachian valve).

### Tributaries of the Inferior Vena Cava

The tributaries of the inferior vena cava can be easily remembered using a simple mnemonic.

> **Mnemonic:** **"I like To Rise So High"**

| Letter | Tributary Vein | Description |
| :--- | :--- | :--- |
| **I** | Iliac veins | Forms the origin of the IVC (Left and Right Common Iliac Veins). |
| **L** | Lumbar veins | 3rd and 4th lumbar veins drain directly into the IVC. |
| **T** | Testicular veins / Ovarian veins | The right gonadal vein drains directly into the IVC, while the left drains into the left renal vein. |
| **R** | Renal veins | Massive veins draining the kidneys. |
| **S** | Suprarenal veins | The right suprarenal vein drains directly into the IVC; the left drains into the left renal vein. |
| **H** | Hepatic veins | Drain the liver just before the IVC pierces the diaphragm. |

### Embryological Development

The development of the inferior vena cava is highly complex, forming from a fusion of multiple distinct embryonic venous systems:

1.  **Hepatic segment:** Derived from the cranial part of the right vitelline vein (right hepatocardiac channel).
2.  **Renal segment:** Derived from the right subcardinal vein and the supracardinal-subcardinal anastomosis.
3.  **Post-renal (lower) segment:** Derived from the right supracardinal vein and the sacrocardinal vein.

### Clinical Anatomy and Pathology

*   **Aortocaval Compression Syndrome:** In pregnant women lying supine, the heavy gravid [[uterus]] can compress the inferior vena cava and abdominal aorta against the spine. This drastically reduces venous return, leading to maternal hypotension and potentially loss of consciousness.
*   **Inferior Vena Cava Thrombosis:** Thrombosis or extrinsic compression (e.g., from a tumor) of the IVC causes severe edema of the lower limbs and back. In such occlusions, venous blood bypasses the blockage to reach the superior vena cava via extensive collateral circulation. Major pathways include the [[azygos vein]], [[hemiazygos vein]], vertebral venous plexus, and superficial veins of the thoracic and abdominal walls (like the thoracoepigastric veins).
*   **Azygos Continuation of Inferior Vena Cava:** A congenital anomaly where the hepatic segment of the IVC fails to develop. Blood from the lower body bypasses the missing segment by draining directly into the azygos vein, which enlarges significantly and empties into the superior vena cava. The hepatic veins then open directly into the right atrium independently.
*   **Double Vena Cava Syndrome:** Occurs embryologically if the left sacrocardinal vein persists alongside the right, resulting in a bilateral inferior vena cava below the renal level.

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
