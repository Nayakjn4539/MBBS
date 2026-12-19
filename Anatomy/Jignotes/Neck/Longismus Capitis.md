---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1103
---
# Longismus Capitis

### Longissimus Capitis

The **Longissimus capitis** is a long, slender muscle belonging to the deep (intrinsic) muscles of the back. It forms the intermediate column of the erector spinae muscle group and plays a crucial role in the movement and stabilization of the head and neck. 

> [!warning] Diagram Alert
> Anatomical connections and relations of the Longissimus capitis muscle including the roof of the suboccipital triangle

#### Anatomical Classification and Location
*   **Muscle Layer:** It is classified within the 3rd layer of the back muscles (true muscles of the back).
*   **Column Placement:** It lies in the intermediate column of the erector spinae mass.
*   **Mnemonic:** To remember the columns of the erector spinae, use the mnemonic ***"I Love Sunshine"*** (Iliocostalis, Longissimus, Spinalis).

#### Structural Relations in the Neck
*   **Superficial Relations:** It lies deep to the splenius capitis muscle. During anatomical dissection, the splenius capitis must be cut from the mastoid process and reflected downwards to fully expose the longissimus capitis. 
*   **Medial Relations:** It lies lateral to the semispinalis capitis.
*   **Suboccipital Triangle:** The longissimus capitis (along with the occasional contribution from the splenius capitis) forms the *lateral portion of the roof* of the [[suboccipital triangle]]. The medial portion of this roof is formed by dense fibrous tissue covered by the semispinalis capitis.

#### Origin, Insertion, Innervation, and Action
*(Note: While the provided sources explicitly confirm the cranial attachment and general nerve supply, the specific inferior origins are supplemented from standard anatomical knowledge for completeness).*

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises from the transverse processes of the upper thoracic vertebrae (T1-T5) and the articular processes of the lower cervical vertebrae (C4-C7) *(Standard anatomical knowledge)*. |
| **Insertion** | Attaches superiorly to the posterior margin of the **mastoid process** of the temporal bone. |
| **Nerve Supply** | Supplied by the dorsal primary rami of the cervical spinal nerves, which is characteristic of all true muscles of the back. |
| **Blood Supply** | Muscular branches of the vertebral and occipital arteries *(Standard anatomical knowledge)*. |
| **Action** | **Bilateral contraction:** Extends the head and neck. <br>**Unilateral contraction:** Laterally flexes and rotates the head to the ipsilateral (same) side. |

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
