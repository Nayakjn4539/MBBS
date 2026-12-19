---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Muscles
up: 559
---

# Psoas Minor

### Psoas Minor Muscle

The **psoas minor** is a small, slender, and frequently absent muscle belonging to the muscles of the posterior abdominal wall. When present, it is situated immediately anterior to the much larger psoas major muscle. Because it is considered a vestigial structure in humans, it is only present in approximately 33% to 65% of individuals.

#### Anatomical Attachments

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the sides of the bodies of the **T12 and L1 vertebrae** and the intervening intervertebral disc. |
| **Insertion** | The muscle belly ends in a long, flat tendon that inserts into the pecten pubis (pectineal line) and the iliopubic eminence. Additionally, its tendon blends distally with the iliac fascia. |

> [!warning] Diagram Alert
> anterior view of the posterior abdominal wall highlighting the psoas minor muscle over the psoas major

#### Neurovascular Supply and Action

| Feature | Description |
| :--- | :--- |
| **Nerve Supply** | Ventral rami of the **L1 spinal nerve** (a branch of the [[lumbar plexus]]). |
| **Action** | Acts as a **weak flexor of the trunk** (lumbar vertebral column). Anatomical variants suggest it also functions to tense the underlying iliac fascia. |

#### Key Morphological and Clinical Features

*   **Morphological Variation:** The psoas minor is highly variable and serves as a classic example of human evolutionary regression. 
*   **Relationship to Psoas Major:** It lies directly on the anterior surface of the psoas major. Its long, flat tendon can sometimes be mistaken for a nerve or fascial thickening during dissection or surgery.
*   **Fascial Connections:** Recent anatomical proposals suggest that the tension produced by the contraction of the psoas minor may be transferred throughout the iliac fascia and into the proximal part of the fascia lata of the thigh.

#### Mnemonic for Psoas Minor Attachments and Nerve
To remember the Origin, Nerve, and Insertion, remember: **T**welve **L**ittle **1**ndians **P**layed **P**eacefully.
*   **T**welve: **T12** (Origin)
*   **L**ittle **1**ndians: **L1** (Origin and Nerve supply)
*   **P**layed **P**eacefully: **P**ecten **P**ubis (Insertion)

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
