---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1082
---
# Orbiculais Oris

# Orbicularis Oris

The **orbicularis oris** is a prominent subcutaneous muscle of facial expression situated circumferentially around the mouth. It acts as the primary sphincter of the oral cavity, directly controlling the opening and closing of the lips.

> [!warning] Diagram Alert
> anterior view of the face showing the concentric arrangement of the orbicularis oris muscle around the oral opening

### Anatomical Details

| Feature | Description |
| :--- | :--- |
| **Muscle Type** | Subcutaneous striated muscle of facial expression. |
| **Structural Parts** | Architecturally, it is divided into a *marginal part* and a *labial part*. |
| **Nerve Supply** | Motor innervation is provided by the [[Facial nerve]] (Cranial Nerve VII). Specifically, it is supplied by the buccal and marginal mandibular terminal branches. |
| **Arterial Supply** | Richly supplied by the facial artery, primarily via its superior and inferior labial branches. |

### Functions and Actions

*   **Sphincter Action:** It serves as the central sphincter of the Oral fissure, forcefully or gently closing the mouth and lips. 
*   **Antagonistic Muscles:** Its constricting sphincter action is directly opposed by the dilators of the mouth, which encompass all other facial muscles attaching around the oral cavity (with the exception of the mentalis muscle).
*   **Complex Movements:** Working in strict coordination with the Buccinator muscle, it facilitates the actions of whistling and kissing by pursing and protruding the lips.
*   **Speech:** As an articulator, it is essential for shaping the lips to produce distinct phonetic sounds during speech.

### Clinical Anatomy

*   **Bell's palsy**: A unilateral lower motor neuron lesion of the facial nerve results in the paralysis of the muscles of facial expression, including the orbicularis oris on the affected side.
*   **Clinical Presentation**: Loss of the orbicularis oris sphincter mechanism leads to an inability to close the mouth tightly, the continuous dribbling of saliva from the angle of the mouth, and a complete inability to whistle or purse the lips.

### Mnemonic & Easy to Remember Facts

*   **The "Kissing Muscle":** An easy way to remember its primary function is the classic anatomical quote, *"Kiss is the anatomical juxtaposition of two orbicularis oris in a state of contraction"*.
*   **Mnemonic for Facial Nerve Branches:** To remember the branches of the facial nerve that innervate the orbicularis oris and surrounding facial muscles, use **T**en **Z**ebras **B**it **M**y **C**at (*Temporal, Zygomatic, Buccal, Marginal mandibular, Cervical*).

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
