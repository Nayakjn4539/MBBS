---
status: pending
tags: []
subject: Physiology
topic: Sensory Abnormalities
up: 1210
---

# Brown-Séquard Syndrome 

## Definition
Brown-Séquard syndrome is a characteristic and easily recognized clinical neurological condition resulting from a functional or anatomical hemisection of the spinal cord [i]. This unilateral damage interrupts specific ascending sensory pathways and descending motor pathways, leading to a distinct pattern of ipsilateral and contralateral deficits [i].

## Etiology
Although a precise, clean spinal hemisection is clinically rare, the syndrome itself is relatively common due to unilateral injuries or localized pathologies affecting one side of the spinal cord. Common causes include [i]:
*   **Spinal cord trauma** (e.g., penetrating injuries such as a stab or gunshot wound)
*   **Spinal cord tumor** (compressing one half of the cord)
*   **Degenerative disk disease**
*   **Spinal ischemia** (localized disruption of blood supply)

> [!warning] Diagram Alert
> transverse section of the spinal cord showing a hemisection highlighting the damage to the dorsal column, corticospinal tract, and spinothalamic tract on one side

## Pathophysiology & Clinical Features
The clinical presentation is defined by the specific tracts damaged on the hemisected side of the spinal cord. The syndrome is classically characterized by three major tract deficits [i]:

### 1. Damage to the Dorsal Column Pathway
*   **Anatomy:** Involves the [[fasciculus gracilis]] and [[fasciculus cuneatus]] which carry sensory information up the same side of the spinal cord before crossing over in the medulla [i].
*   **Clinical Deficit:** Leads to an **ipsilateral loss** of discriminative touch, vibration sense, and proprioception *below* the level of the lesion [i].

### 2. Damage to the Ventrolateral Spinothalamic Tract
*   **Anatomy:** Carries pain and temperature fibers that cross over (decussate) to the opposite side of the spinal cord almost immediately upon entering (usually ascending one or two segments before crossing) [i].
*   **Clinical Deficit:** Leads to a **contralateral loss** of pain sensation and temperature sensation beginning one or two segments *below* the level of the lesion [i].

### 3. Damage to the Corticospinal Tract
*   **Anatomy:** The major descending motor pathway that has already crossed in the medulla and travels down the ipsilateral side of the spinal cord to innervate muscles [i].
*   **Clinical Deficit:** Produces **ipsilateral weakness**, spasticity, and hypertonia in specific muscle groups on the same side of the body (classic signs of upper motor neuron damage) [i].

---

## Summary of Tract Lesions and Deficits

| Damaged Tract | Type of Pathway | Type of Deficit | Side of Body Affected |
| :--- | :--- | :--- | :--- |
| **Dorsal Column** | Ascending Sensory | Loss of fine touch, vibration, proprioception | **Ipsilateral** (below lesion) |
| **Corticospinal Tract** | Descending Motor | Weakness, spasticity, [[paralysis]] | **Ipsilateral** (below lesion) |
| **Spinothalamic Tract** | Ascending Sensory | Loss of pain sensation and temperature sensation | **Contralateral** (1-2 segments below lesion) |

---

### Memory Aid / Mnemonic
To easily remember the crossed vs. uncrossed signs in Brown-Séquard syndrome, use the mnemonic **"MVP"**:
*   **M**otor (**Corticospinal tract**) is **Ipsilateral**
*   **V**ibration & **P**roprioception (**Dorsal columns**) are **Ipsilateral**
*   *Therefore, Pain and Temperature must be the odd ones out (Contralateral!)*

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
