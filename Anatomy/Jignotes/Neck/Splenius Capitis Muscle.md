---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1101
---
# Splenius Capitis Muscle

> [!warning] Diagram Alert
> Posterior view of the neck showing the superficial and deep muscle layers, highlighting the splenius capitis attaching to the mastoid process

**Classification and Location**
* The **splenius capitis** is a broad, strap-like muscle located in the posterior aspect (back) of the neck.
* It is classified under the **second layer** of the muscles of the back.
* Structurally, it acts as a prominent landmark in the cervical region by forming the muscular floor of the posterior triangle of neck. 

**Anatomical Attachments & Innervation**
*Morphological Note:* The term *splenius* comes from the Greek word *splenion* (meaning "bandage"), as the muscle wraps around and binds the deeper neck muscles just like a bandage. 

| Feature | Anatomical Description |
| :--- | :--- |
| **Insertion** | Fibers course upward and laterally to insert into the mastoid process of the temporal bone (lying deep to the sternocleidomastoid muscle) and the occipital bone just below the lateral third of the superior nuchal line. |
| **Nerve Supply** | Innervated by the **dorsal rami of C1–C6** spinal nerves. |
| **Primary Actions** | **Bilateral contraction:** Extends the head and cervical spine. <br> **Unilateral contraction:** Laterally flexes and rotates the head to the same (ipsilateral) side. |

**Key Anatomical Relations**
* **Superficial Relations:** The muscle is largely covered by the trapezius (inferomedially) and the sternocleidomastoid (superolaterally). 
* **Deep Relations:** It lies directly superficial to the semispinalis capitis and longissimus capitis muscles.
* **Suboccipital Region:** In the upper neck, the splenius capitis (along with the longissimus capitis) occasionally forms the lateral portion of the roof covering the [[suboccipital triangle]].

*Mnemonic for Splenius Capitis Action:*
Think **"Spin to the Same Side"** – Unilateral contraction of the **S**plenius capitis **S**pins (rotates) the head to the **S**ame side. 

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
