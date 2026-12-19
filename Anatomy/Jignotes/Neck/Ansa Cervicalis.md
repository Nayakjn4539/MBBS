---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1098
---
# Ansa Cervicalis

The ansa cervicalis (also historically referred to as the ansa hypoglossi) is a loop of nerves belonging to the [[cervical plexus]] that provides motor innervation to the strap muscles of the neck. 

#### Location and Relations
* **Location:** It is situated in the anterior triangle of the neck (primarily crossing the carotid and muscular triangles).
* **Relations:** The loop lies embedded in or superficial to the anterior wall of the [[carotid sheath]], lying directly anterior to the internal jugular vein and common carotid artery.

#### Formation and Roots
The ansa cervicalis is formed by the union of two distinct nerve roots derived from the ventral rami of the upper cervical spinal nerves:

1. **Superior Root (*Descendens Hypoglossi*):**
   * Formed entirely by fibers from the **C1 spinal nerve**.
   * These C1 fibers transiently join and hitchhike along the [[hypoglossal nerve]] (Cranial Nerve XII).
   * They leave the hypoglossal nerve to descend anterior to the internal and common carotid arteries.
2. **Inferior Root (*Descendens Cervicalis*):**
   * Formed by fibers from the ventral rami of **C2 and C3 spinal nerves**.
   * It descends obliquely, often spiraling around the internal jugular vein, to loop forward and merge with the superior root.

> [!warning] Diagram Alert
> flowchart showing the formation of ansa cervicalis from c1 c2 c3 roots and its branches to the infrahyoid muscles

#### Target Supply (Motor Innervation)
The ansa cervicalis provides motor innervation to the majority of the infrahyoid muscles (strap muscles), which function to depress the hyoid bone during swallowing and speaking. 

**Muscles supplied by the Ansa Cervicalis:**
* **S**ternohyoid
* **O**mohyoid (Superior and Inferior bellies)
* **S**ternothyroid

**Exceptions:** 
The **Thyrohyoid** and **Geniohyoid** muscles are *not* supplied by the ansa cervicalis loop itself. Instead, they receive direct motor innervation from a separate branch of C1 fibers that travel directly off the hypoglossal nerve.

#### Summary of Innervation

| Nerve Branch / Root | Origin / Spinal Level | Muscle(s) Innervated |
| :--- | :--- | :--- |
| **Superior Root** | C1 | Superior belly of Omohyoid |
| **Inferior Root** | C2, C3 | Inferior belly of Omohyoid, Sternohyoid, Sternothyroid |
| **Direct C1 Branch** *(Not Ansa proper)* | C1 | Thyrohyoid, Geniohyoid |

#### Fun Mnemonic to Remember
To remember the muscles supplied by the Ansa Cervicalis, just use the distress signal **SOS**:
* **S**ternohyoid
* **O**mohyoid
* **S**ternothyroid

*(To remember the exception, just think: "The **Thyrohyoid** is **T**oo **H**igh for the loop!")*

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
