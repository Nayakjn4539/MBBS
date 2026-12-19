---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1099
---
# Muscular Triangle

### Boundaries of the Muscular Triangle

The muscular triangle is a subdivision of the anterior triangle of the neck. It is a paired, triangular-shaped space situated in the lower, anterior aspect of the neck. 

*   **Anteriorly:** The anterior median line of the neck (extending from the hyoid bone down to the sternum).
*   **Posterosuperiorly:** The superior belly of the omohyoid muscle.
*   **Posteroinferiorly:** The lower part of the anterior border of the sternocleidomastoid muscle.

> [!warning] Diagram Alert
> boundaries and muscular contents of the muscular triangle of the neck

### Contents of the Muscular Triangle

The contents of this triangle are primarily muscular, alongside vital deep visceral structures of the neck. 

**1. Superficial Structures (Infrahyoid Muscles)**
These are a group of four ribbon-like muscles, often referred to as the "strap muscles". They lie superficial to the viscera of the neck and are responsible for depressing the hyoid bone and larynx during swallowing and vocalization.
*   Sternohyoid
*   Sternothyroid
*   Thyrohyoid
*   Omohyoid (Superior belly)

**2. Deeper Visceral Structures**
Lying deep to the infrahyoid muscles are the vital viscera of the anterior neck:
*   **Endocrine:** [[Thyroid gland]] and parathyroid glands.
*   **Respiratory:** Larynx and [[Trachea]].
*   **Gastrointestinal:** Pharynx and Oesophagus.

### Infrahyoid Muscles (Strap Muscles) in Detail

The muscular triangle is chiefly defined by the strap muscles. The detailed anatomy of these muscles is summarized below:

| Muscle | Origin | Insertion | Nerve Supply | Action |
| :--- | :--- | :--- | :--- | :--- |
| **Sternohyoid** | Posterior surface of manubrium sterni and adjoining medial end of the clavicle | Lower border of the body of the hyoid bone | [[Ansa cervicalis]] | Depresses the hyoid bone following its elevation during swallowing |
| **Sternothyroid** | Posterior surface of manubrium sterni and 1st costal cartilage | Oblique line on the lamina of the thyroid cartilage | Ansa cervicalis | Depresses the larynx (thyroid cartilage) |
| **Thyrohyoid** | Oblique line on the lamina of the thyroid cartilage | Lower border of the body and greater cornu of the hyoid bone | C1 spinal nerve (via the hypoglossal nerve) | Depresses the hyoid bone; Elevates the larynx if the hyoid is fixed |
| **Omohyoid** (Superior belly) | Intermediate tendon (which connects it to the inferior belly arising from the upper border of the scapula) | Lower border of the body of the hyoid bone, lateral to the sternohyoid | Superior root of ansa cervicalis | Depresses the hyoid bone |

**Mnemonic for Infrahyoid Muscles:**
Remember the phrase **"TOSS"** to recall the four strap muscles found in and around the muscular triangle:
*   **T**hyrohyoid
*   **O**mohyoid
*   **S**ternohyoid
*   **S**ternothyroid

*(Note: "TOSS" also helps to remember that the **T**hyrohyoid is the only one NOT supplied by the ansa cervicalis, but by C1 via the hypoglossal nerve).*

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
