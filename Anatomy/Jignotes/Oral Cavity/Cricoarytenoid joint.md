---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1172
---
### Cricoarytenoid Joint

The cricoarytenoid joint is a paired, highly specialized articulation located within the larynx. It is crucial for both phonation (speech) and respiration, as it dictates the opening and closing of the vocal folds. 

#### Type of Joint
It is a **plane synovial joint** (diarthrosis). Despite being classified as a plane joint, its unique capsular and ligamentous attachments allow for a combination of complex movements rather than simple planar gliding.

#### Articular Surfaces
The joint connects two key laryngeal cartilages:
*   **Cricoid Cartilage:** The superior-lateral sloping aspect of the posterior *lamina* of the cricoid cartilage.
*   **Arytenoid Cartilage:** The broad, concave base of the pyramid-shaped [[arytenoid cartilage]].

#### Movements
Movements at the cricoarytenoid joint alter the tension, length, and distance between the vocal ligaments (true vocal cords). The joint permits two primary types of movement:
*   **Gliding (Translatory movement):** The arytenoid cartilages can glide medially (towards each other) to close the posterior portion of the glottis, or laterally (away from each other) to open it.
*   **Rotation:** The arytenoids rotate around an approximate vertical axis. 
    *   *Medial rotation* of the vocal process brings the vocal ligaments together (adduction).
    *   *Lateral rotation* of the vocal process pulls the vocal ligaments apart (abduction).

#### Muscles Acting on the Joint
The intrinsic muscles of the larynx attach to the muscular processes and bodies of the arytenoids to manipulate this joint. 

| Muscle | Attachment on Arytenoid | Action at the Joint | Effect on Vocal Folds |
| :--- | :--- | :--- | :--- |
| **Posterior cricoarytenoid** | Muscular process | Rotates muscular process medially | **Abduction** (Opens the rima glottidis) |
| **Lateral cricoarytenoid** | Muscular process | Rotates muscular process laterally | **Adduction** (Closes the rima glottidis) |
| **Transverse arytenoid** | Posterior surface | Glides arytenoids medially | **Adduction** (Closes the posterior airway) |
| **Oblique arytenoid** | Posterior surface | Glides arytenoids medially | **Adduction** (Acts as a sphincter for laryngeal inlet) |

*Mnemonic to remember the sole abductor:*
**"Please Come Apart"** = **P**osterior **C**rico**A**rytenoid abducts (pulls apart) the vocal folds!

#### Nerve Supply
All intrinsic muscles that act upon the cricoarytenoid joint are supplied by the **recurrent laryngeal nerve**, which is a major branch of the **[[vagus nerve]]** (Cranial Nerve X). 

#### Clinical Anatomy
*   **Safety Muscle of the Larynx:** The posterior cricoarytenoid is critically known as the "safety muscle" of the larynx because it is the *only* muscle capable of abducting the vocal cords. If bilateral paralysis occurs (e.g., from iatrogenic injury to both recurrent laryngeal nerves during a thyroidectomy), the vocal folds will snap shut into an adducted position, causing life-threatening airway obstruction. 
*   **Systemic Joint Disease:** Because the cricoarytenoid is a true synovial joint, it is susceptible to systemic inflammatory arthropathies such as *Rheumatoid Arthritis*. Involvement here can cause joint stiffness, fixation, hoarseness, and stridor.

> [!warning] Diagram Alert
> Superior view illustration of the cricoid and arytenoid cartilages showing the axis of the cricoarytenoid joint, highlighting the rotatory and gliding movements that open and close the vocal folds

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
