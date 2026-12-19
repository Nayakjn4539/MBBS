---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1134
---
# Carotid Sheath

**Definition and Formation**
The carotid sheath is a tubular condensation of fibroareolar tissue surrounding the main vascular and neural structures of the neck. 
* It is derived from the blending of all three layers of the deep cervical fascia: the investing layer, the pretracheal layer, and the prevertebral layer.
* **Anteriorly:** Formed predominantly by the pretracheal fascia.
* **Posteriorly:** Formed by the prevertebral fascia.
* The sheath is notably loose and thin over the [[Internal jugular vein]] to allow for adequate expansion of the vessel during periods of increased venous return.

> [!warning] Diagram Alert
> transverse section of the neck showing the carotid sheath, its contents, and its relationship with the deep cervical fascia and sympathetic chain

**Contents**
The structures housed inside the sheath change slightly depending on whether you are looking at its upper extent (near the skull base) or its lower extent (root of the neck).

*Primary Contents:*
1. **Arteries:** The Common carotid artery (in the lower part of the neck) and the [[Internal carotid artery]] (in the upper part of the neck).
2. **Vein:** Internal jugular vein, which lies lateral to the arteries.
3. **Nerve:** Vagus nerve (Cranial Nerve X), which lies posteriorly in the groove between the artery and the vein.

*Structures Traversing the Sheath (False Contents):*
In the uppermost part of the carotid sheath, several other cranial nerves traverse the sheath for a short distance before exiting to reach their target structures:
* Glossopharyngeal nerve (CN IX)
* Accessory nerve (CN XI)
* Hypoglossal nerve (CN XII) 

> **Mnemonic for Carotid Sheath Main Contents:**
> **I** **C**an **V**iew **10** **V**essels!
> **I** = **I**nternal jugular vein
> **C** = **C**ommon & Internal Carotid arteries
> **V** = **V**agus nerve (CN **10**)

**Relations of the Carotid Sheath**

| Aspect | Anatomical Relations |
| :--- | :--- |
| **Anterior / Anterolateral** | The [[Ansa cervicalis]] is a distinct nerve loop embedded directly in the anterior wall of the sheath. The Sternocleidomastoid muscle covers the sheath anterolaterally. |
| **Posterior** | The Cervical Sympathetic trunk lies directly posterior to the sheath, embedded in the connective tissue between the carotid sheath and the prevertebral fascia. The Scalenus anterior muscle is also related posteriorly. |
| **Medial** | Trachea, esophagus, and recurrent laryngeal nerve, along with the lobes of the thyroid gland. |

**Clinical Anatomy**
*   **Pathways for Infection:** Due to the tubular nature of the sheath and its continuation downwards into the thorax, infections from the head and neck can track along the fascial planes of the sheath, potentially leading to severe complications like mediastinitis.
*   **Central Venous Cannulation:** The internal jugular vein is frequently utilized for central venous catheterization. A thorough anatomical knowledge of its position relative to the common carotid artery (medial) and vagus nerve (posterior) within the sheath is critical to avoid accidental arterial puncture or nerve injury.
*   **Vascular Expansion:** The anatomical design of the fascial layers ensures that the sheath is unyielding over the artery but thin over the vein. This effectively allows the vein to dilate during increased blood flow while utilizing arterial pulsations to aid venous return.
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
