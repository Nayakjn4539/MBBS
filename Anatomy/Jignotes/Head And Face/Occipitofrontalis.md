---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1074
---
# Occipitofrontalis

The **occipitofrontalis** (also known as the epicranius muscle) is a broad, musculo-fibrous sheet that covers the superior aspect of the cranial vault. Functionally classified as one of the **muscles of facial expression**, it plays a critical role in the movement of the scalp and the upper face. 

### Structure and Attachments
The muscle does not have a continuous bony attachment; rather, it is composed of two distinct muscular bellies (anterior and posterior) united by a broad, tough, intermediate tendinous sheet.

| Muscle Belly | Proximal Attachment (Origin) | Distal Attachment (Insertion) |
| :--- | :--- | :--- |
| **Occipital belly (Occipitalis)** | Lateral part of the highest/superior nuchal lines and the external occipital protuberance. | Blends anteriorly into the epicranial aponeurosis. |
| **Frontal belly (Frontalis)** | Arises superiorly from the epicranial aponeurosis (has no bony attachments). | Inserts into the skin and superficial fascia of the eyebrows and root of the nose. |

### The Epicranial Aponeurosis (Galea Aponeurotica)
The two muscle bellies are connected by the **epicranial aponeurosis**, a dense fibrous sheet that forms the structural core of the scalp. 
*   **Superficial Relations:** It is firmly adherent to the overlying skin and superficial fibroadipose fascia.
*   **Lateral Attachments:** On each side, the aponeurosis is attached to the superior temporal line, sending down a thin expansion that passes over the temporal fascia to attach to the zygomatic arch.

### Nerve Supply
Like all muscles of facial expression, the occipitofrontalis is innervated by the **[[facial nerve]]** (Cranial Nerve VII):
*   **Frontal belly:** Supplied by the temporal branches of the facial nerve.
*   **Occipital belly:** Supplied by the posterior auricular branch of the facial nerve.

### Actions and Facial Expression
*   **Frontal belly:** Contracts to elevate the eyebrows and pull the scalp forward. This action produces transverse (horizontal) wrinkles across the forehead, which typically conveys the facial expression of **surprise** or fright. 
*   **Occipital belly:** Retracts the scalp backwards, acting as a synergist to anchor the aponeurosis so the frontal belly can effectively raise the eyebrows. 

### Clinical Anatomy & Neurological Testing
*   **Testing the Frontalis:** To evaluate the integrity of the facial nerve (specifically the temporal branch), ask the patient to **look upwards without moving their head**. Observe the forehead for the normal, symmetric appearance of horizontal wrinkles. In cases of lower motor neuron facial nerve palsy (e.g., Bell's palsy), the forehead will remain smooth and unwrinkled on the affected side. 
*   **Scalp Wounds:** The occipitofrontalis dictates how scalp lacerations behave. Because the muscle bellies exert anterior and posterior tension on the epicranial aponeurosis, **coronal (transverse) cuts** through the scalp that pierce the aponeurosis will **gape widely**. 

> [!warning] Diagram Alert
> lateral view of the head demonstrating the frontal and occipital bellies of the occipitofrontalis and the intervening epicranial aponeurosis

### Mnemonic
To remember the tissue layers covering the cranial vault and the exact location of the occipitofrontalis muscle network, use the classic **SCALP** mnemonic. The muscle and its aponeurosis form the central "A" layer.
*   **S** - Skin
*   **C** - Connective tissue (dense, vascular)
*   **A** - **Aponeurosis** (Epicranial aponeurosis connecting the occipitofrontalis bellies)
*   **L** - Loose areolar tissue (the "danger space")
*   **P** - Pericranium (periosteum of the skull bones)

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
