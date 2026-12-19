---
status: pending
tags: []
subject: Anatomy
topic: Perineal Ligaments
up: 753
---

# Posterior Sacroiliac Ligament

The posterior sacroiliac ligament (also referred to as the dorsal sacroiliac ligament) is an exceptionally strong, thick fibrous band situated on the posterior aspect of the [[sacroiliac joint]]. It securely connects the sacropelvic surface of the [[ilium]] to the dorsal aspect of the [[sacrum]], acting as a primary stabilizer of the pelvic ring and ensuring the efficient transmission of body weight from the vertebral column to the lower limbs.

#### Anatomical Divisions and Attachments
The ligament lies superficial to the deeply placed interosseous sacroiliac ligament and is traditionally divided into two distinct components based on the direction and length of their fibers:

1. **Short Posterior Sacroiliac Ligament (Superior Part)**
   *   **Fibers:** Runs obliquely and horizontally.
   *   **Origin:** Arises from the first and second transverse tubercles on the posterior surface of the sacrum.
   *   **Insertion:** Attaches to the iliac tuberosity and the internal lip of the posterior iliac crest.

2. **Long Posterior Sacroiliac Ligament (Inferior Part)**
   *   **Fibers:** Runs vertically/longitudinally.
   *   **Origin:** Arises from the third transverse tubercle of the sacrum.
   *   **Insertion:** Attaches to the posterior superior iliac spine (PSIS). 
   *   **Structural Merging:** Inferiorly, the long posterior sacroiliac ligament becomes directly continuous with and blends into the [[sacrotuberous ligament]].

| Anatomical Feature | Description |
| :--- | :--- |
| **Superior Relations** | Continuous with the iliolumbar ligament |
| **Deep Relations** | Covers the interosseous sacroiliac ligament |
| **Inferior Relations** | Blends intimately with the sacrotuberous ligament |
| **Muscular Relations** | Provides a strong point of origin for the erector spinae and the gluteus maximus muscles |

#### Functional Anatomy and Biomechanics
*   **Weight Transmission:** The posterior sacroiliac ligament forms part of the critical posterior bony-ligamentous arch. This arch acts as a suspension bridge that transfers the downward thrust of the body weight from the sacrum to the ilia.
*   **Joint Stabilization:** By spanning the posterior gap between the sacrum and the ilium, it resists the tendency of the iliac bones to separate under load.
*   **Limitation of Movement:** It strictly limits the anterior and downward displacement of the sacral promontory (nutation) and counter-nutation, effectively locking the sacroiliac joint during weight-bearing activities. 

> [!warning] Diagram Alert
> posterior view of the bony pelvis showing the attachments of the short and long posterior sacroiliac ligaments alongside the sacrotuberous ligament

#### Clinical Significance
*   **Sacroiliac Joint Dysfunction:** Because the long posterior sacroiliac ligament restricts counter-nutation (backward nodding of the sacral base), it is a frequent source of lower back and pelvic girdle pain, especially during pregnancy or postpartum when pelvic ligaments become lax.
*   **Palpation:** The long posterior sacroiliac ligament can be clinically palpated just inferior to the posterior superior iliac spine (PSIS). Tenderness in this exact area is a hallmark sign of ligamentous strain or sacroiliitis. 

**Mnemonic to remember the major posterior ligaments stabilizing the pelvic ring:**
**P**elvic **S**tability **I**s **S**ecure
*   **P**osterior sacroiliac ligament
*   **S**acrotuberous ligament
*   **I**nterosseous sacroiliac ligament
*   **S**acrospinous ligament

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
