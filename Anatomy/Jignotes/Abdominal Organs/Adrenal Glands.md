---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 673
---

# Adrenal Glands

### Location 
The Adrenal Glands (suprarenal glands) are paired, golden-yellow endocrine organs situated retroperitoneally on the posterior abdominal wall. 
*   **Position:** They lie in the epigastrium, immediately superior and slightly anterior to the superior pole of each kidney.
*   **Vertebral Level:** They rest against the crura of the diaphragm, opposite the vertebral end of the 11th intercostal space and the 12th rib.

### External Features and Relations
The right and left glands are distinctly asymmetrical in shape and anatomical relations. 

| Feature | Right Adrenal Gland | Left Adrenal Gland |
| :--- | :--- | :--- |
| **Shape** | Pyramidal or triangular | Semilunar or crescentic (flattened anteroposteriorly) |
| **Size** | Slightly smaller | Marginally larger |
| **Anterior Relations** | [[Inferior vena cava]] (medially) and bare area of the liver (laterally) | Cardiac end of stomach, pancreas, and splenic artery |
| **Posterior Relations** | Right crus of the diaphragm, right kidney | Left crus of the diaphragm, left kidney |
| **Medial Relations** | Coeliac ganglion | Coeliac ganglion |

> [!warning] Diagram Alert
> anatomical position and anterior/posterior relations of the right and left adrenal glands on the superior poles of the kidneys

### Sheaths and Coverings
*   **Renal Fascia:** The adrenal glands are enclosed within the Renal fascia (Gerota's fascia) alongside the kidneys.
*   **Intervening Septum:** Despite sharing the same fascial compartment, the adrenal glands are separated from the kidneys by a delicate layer of loose connective tissue (a fascial septum). *Note: Because of this septum, if the kidney descends (nephroptosis), the adrenal gland remains in its normal position.*
*   **Capsule:** Each gland is invested by a thick collagenous true capsule from which fine trabeculae extend deep into the cortical tissue, carrying an arterial plexus.

### Internal Structure
Macroscopically and functionally, the gland is divided into two distinct parts:
1.  **Cortex (Outer 90%):** Derived from the mesoderm (coelomic epithelium). It secretes vital steroid hormones and is subdivided into three zones:
    *   *Zona Glomerulosa (outer):* Secretes mineralocorticoids (e.g., aldosterone).
    *   *Zona Fasciculata (middle):* Secretes glucocorticoids (e.g., cortisol).
    *   *Zona Reticularis (inner):* Secretes sex hormones (androgens).
2.  **Medulla (Inner 10%):** Derived from neuroectoderm (neural crest cells). It contains chromaffin cells (pheochromocytes) that secrete catecholamines (adrenaline and noradrenaline).

### Blood Supply
The adrenal glands are highly vascularized to support their endocrine function.
*   **Arterial Supply:** Each gland is supplied by three arteries:
    1.  **Superior suprarenal artery:** A branch of the inferior phrenic artery.
    2.  **Middle suprarenal artery:** A direct branch of the abdominal aorta.
    3.  **Inferior suprarenal artery:** A branch of the renal artery.
*   **Venous Drainage:** The venous drainage is highly asymmetrical and relies on a single large vein per side:
    *   **Right suprarenal vein:** Very short; drains directly into the posterior aspect of the inferior vena cava.
    *   **Left suprarenal vein:** Longer; runs inferomedially to drain into the left renal vein.

> **Mnemonic for Venous Drainage:**
> **L**eft goes to the **L**eft Renal (Longer).
> **R**ight goes to the IVC (**R**apid and short).

### Nerve Supply
*   The glands are richly innervated by the **coeliac and renal plexuses**, which carry preganglionic sympathetic fibers from the lower thoracic splanchnic nerves (T10–L1).
*   **Unique Feature:** The myelinated preganglionic sympathetic fibers bypass the cortex and directly synapse on the chromaffin cells of the medulla. The chromaffin cells essentially act as modified postganglionic sympathetic neurons, releasing hormones directly into the bloodstream in response to stress (the "fight or flight" response).

### Clinical Correlations
*   **Addison's disease:** Chronic insufficiency of the adrenal cortex (often due to autoimmune atrophy or tuberculosis). It presents with severe muscular weakness, low blood pressure, weight loss, and characteristic hyperpigmentation of the skin and mucous membranes.
*   **Cushing's Syndrome:** Caused by hypersecretion of glucocorticoids from the zona fasciculata. It manifests as central obesity, a "moon face," hirsutism, hypertension, and diabetes.
*   **[[General Medicine/Jignotes/Endocrine/Pheochromocytoma|Pheochromocytoma]]:** A benign, catecholamine-secreting tumor of the adrenal medulla. It presents clinically with paroxysmal (episodic) attacks of severe hypertension, headaches, excessive sweating, and palpitations.
*   **Surgical Risk (Right Adrenalectomy):** Due to the extremely short right suprarenal vein draining directly into the inferior vena cava, surgical resection of the right adrenal gland carries a high risk of inadvertent avulsion and massive, life-threatening hemorrhage. 
*   **Adrenal Rests:** Small, ectopic accessory nodules of cortical tissue can sometimes be found migrating along the path of gonadal descent. They may be located in the spermatic cord, epididymis, or the broad ligament of the uterus.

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
