---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1136
---
# Stylohyoid Ligament

### Anatomy and Attachments
The **stylohyoid ligament** is a slender, fibrous band that forms a critical suspensory mechanism for the hyoid bone in the neck. 
*   **Superior Attachment:** It is attached to the tip of the styloid process of the temporal bone.
*   **Inferior Attachment:** It extends downwards and forwards to attach to the lesser cornu (horn) of the [[hyoid bone]].

### Embryological Origin
The stylohyoid ligament is a direct derivative of the cartilage of the second pharyngeal arch (also known as Reichert's cartilage). 
*   *Note:* The other skeletal derivatives of the second arch include the stapes, styloid process, lesser cornu of the hyoid, and the upper half of the body of the hyoid bone.

### Relations and Anatomical Significance

#### The Styloid Apparatus
The stylohyoid ligament is a core component of the styloid apparatus, which consists of three muscles and two ligaments attached to the styloid process.

| Category | Structures Included |
| :--- | :--- |
| **Ligaments** | **Stylohyoid ligament**, Stylomandibular ligament |
| **Muscles** | Stylohyoid, Styloglossus, Stylopharyngeus |

*Mnemonic for the Styloid Apparatus (3 Muscles, 2 Ligaments):* 
**"3 Sly Phantoms Gloss over Hyoid, while 2 Ligaments Mandate the Hyoid"**
*   **Ph**antoms = Stylo**ph**aryngeus 
*   **Gloss** = Stylo**gloss**us
*   **Hyoid** = Stylo**hyoid** (muscle)
*   **Mandate** = Stylo**mandibular** (ligament)
*   **Hyoid** = Stylo**hyoid** (ligament)

#### Topographical Relations
As it descends in the neck, the stylohyoid ligament passes through specific anatomical planes:
*   It passes **deep** to the posterior border of the [[hyoglossus muscle]]. 
*   It is accompanied in this region by two other important structures passing deep to the hyoglossus.

*Mnemonic for structures passing deep to the posterior border of the hyoglossus (from above downwards):*
**"God Sends Love"**
1.  **G**lossopharyngeal nerve (Cranial Nerve IX)
2.  **S**tylohyoid ligament
3.  **L**ingual artery

> [!warning] Diagram Alert
> lateral view of the neck showing the styloid process, stylohyoid ligament connecting to the lesser cornu of the hyoid bone, and the components of the styloid apparatus

### Clinical Anatomy
*   **Ossification and Eagle Syndrome:** In some individuals, the stylohyoid ligament can undergo abnormal calcification or ossification. When this elongated bony complex compresses adjacent structures (like the internal or external carotid arteries, or the glossopharyngeal nerve), it results in **Eagle syndrome**. 
*   **Symptoms of Eagle Syndrome:** Patients typically present with a sharp, shooting pain in the throat or neck (referred to the ear), dysphagia (difficulty swallowing), and a sensation of a foreign body stuck in the throat. 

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
