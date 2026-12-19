---
status: pending
tags: []
subject: Anatomy
topic: Perineal Ligaments
up: 761
---

# Fundiform Ligament of Penis

The **fundiform ligament of the penis** is a specialized, thickened band of connective tissue that acts as a primary supportive structure for the external male genitalia.

#### Origin and Derivation
* It is derived from the membranous layer of the [[superficial fascia]] of the anterior abdominal wall, commonly known as Scarpa's fascia. 
* In the median plane, this membranous fascial layer thickens specifically to form both the fundiform ligament of the penis and its deeper counterpart.
* It extends inferiorly from the lower portion of the [[linea alba]].

#### Anatomical Course and Attachments
* As the ligament descends from the anterior abdominal wall towards the pubic region, it splits into two distinct bands or fasciculi.
* These two fascial bands pass on either side of the body of penis, effectively enclosing it like a sling.
* After looping around the penis, the fibers eventually blend into the deeper fascial layers covering the scrotum (dartos fascia).

#### Anatomical Relations
* **Superficial/Deep Relationship:** The fundiform ligament is situated directly *superficial* (anterior) to the deeper [[suspensory ligament of penis]]. 
* **Vascular Relations:** The superficial dorsal vein of the penis courses within the superficial fascia and is topographically related to this superficial ligamentous region. The deep dorsal vein, dorsal arteries, and nerves lie deep to the deep fascia and the suspensory ligament.

#### Function
* The main function of the fundiform ligament, acting in conjunction with the suspensory ligament, is to support and anchor the free, pendulous portion of the penis to the anterior abdominal wall.

> [!warning] Diagram Alert
> sagittal section of the male pelvis showing the attachments of the fundiform ligament and suspensory ligament of the penis relative to the pubic symphysis and linea alba

#### Mnemonic
**"F"**undiform is in **F**ront and **F**orms a sling. 
*(This helps you remember that the Fundiform ligament is superficial/anterior to the suspensory ligament and that its fibers split to form a protective sling around the penis).*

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
