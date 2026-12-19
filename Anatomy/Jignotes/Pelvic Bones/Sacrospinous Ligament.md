---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Bones
up: 681
---

# Sacrospinous Ligament

The sacrospinous ligament is a short, thick, triangular fibrous band situated in the pelvic region, lying deep to the sacrotuberous ligament. It is an essential stabilizing structure of the bony pelvis.

#### Morphology and Embryology
*   Morphologically, the sacrospinous ligament represents the degenerated part of the aponeurosis of the coccygeus muscle. 
*   The development of the sacrospinous ligament and the coccygeus muscle are inversely proportional to each other.

#### Attachments
The ligament is broad medially and tapers laterally, reflecting its triangular shape.

| Aspect | Attachment Site |
| :--- | :--- |
| **Medial (Base)** | Attached to the lateral margins of the lower sacrum and the sacrococcygeal junction. |
| **Lateral (Apex)** | Attached to the tip and margins of the ischial spine. |

#### Anatomical Relations & Sciatic Foramina
Together with the sacrotuberous ligament, the sacrospinous ligament bridges the gap between the hip bone and the sacrum. It plays a critical role in converting the anatomical notches of the hip bone into closed foramina:
*   **Greater sciatic foramen:** The sacrospinous ligament forms the *lower boundary* of this foramen, converting the greater sciatic notch into a completely enclosed space.
*   **Lesser sciatic foramen:** The sacrospinous ligament forms the *upper boundary* of this foramen, converting the lesser sciatic notch into an enclosed space.

> [!warning] Diagram Alert
> posterior view of the bony pelvis showing the sacrotuberous and sacrospinous ligaments converting the sciatic notches into foramina

#### Structures Crossing the Ligament
Several critical neurovascular structures cross the dorsal surface of the ischial spine and the sacrospinous ligament as they exit the greater sciatic foramen to enter the lesser sciatic foramen.

**Mnemonic:** To remember the structures crossing the ischial spine and sacrospinous ligament from lateral to medial, remember **PIN**:
*   **P** - **P**udendal nerve
*   **I** - **I**nternal pudendal vessels (artery and vein)
*   **N** - **N**erve to obturator internus

#### Biomechanics and Functions
*   **Pelvic Stability:** Along with the sacrotuberous and iliolumbar ligaments, it strongly resists the downward and forward thrust of the upper sacrum caused by the weight of the body. 
*   **Prevention of Rotation:** It prevents the lower end of the sacrum (apex) from tilting upwards and backwards under the application of axial body weight, thus preventing abnormal rotation of the sacrum between the iliac bones.

#### Clinical Anatomy
*   **[[Pudendal nerve]] Block:** The ischial spine and the attaching sacrospinous ligament serve as the primary bony/ligamentous landmarks for administering a pudendal nerve block (often used to provide analgesia during childbirth). The needle is directed toward the ischial spine to bathe the nerve in anesthetic as it crosses the ligament.
*   **Pelvic Floor Support:** Due to its intimate relationship with the pelvic floor (coccygeus), it is often utilized in gynecological surgeries (like sacrospinous fixation) to anchor the vaginal vault and treat severe pelvic organ prolapse.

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
