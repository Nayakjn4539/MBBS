---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Bones
up: 549
---

# Ischium

### Features of the Ischium
The ischium forms the posteroinferior part of the hip bone and constitutes the posteroinferior two-fifths of the [[acetabulum]]. It consists of a massive body and a ramus, which together with the pubis frames the [[obturator foramen]]. 

#### The Body of the Ischium
The body is a thick, massive block of bone lying below and behind the acetabulum. It presents with two ends, three borders, and three surfaces:

**Ends:**
*   **Upper End:** Forms the posteroinferior two-fifths of the acetabulum, fusing with the ilium and pubis.
*   **Lower End:** Forms the massive ischial tuberosity and gives off the ramus of the ischium, which projects at an acute angle.

**Borders:**
*   **Anterior Border:** Forms the posterior margin of the obturator foramen.
*   **Posterior Border:** Continuous superiorly with the posterior border of the ilium. It bears a prominent pointed projection called the ischial spine. Immediately below this spine lies the lesser sciatic notch. 
*   **Lateral Border:** Forms the lateral margin of the ischial tuberosity.

**Surfaces:**
*   **Femoral Surface:** Located between the anterior and lateral borders, facing the thigh.
*   **Dorsal Surface:** Continuous above with the gluteal surface of the ilium. From top to bottom, it presents a convex surface adjoining the acetabulum, a wide shallow groove, and the upper aspect of the ischial tuberosity.
*   **Pelvic Surface:** Smooth, forming part of the lateral wall of the true pelvis.

#### The Ischial Tuberosity
The ischial tuberosity is the major weight-bearing prominence when in a seated position. It is anatomically divided for specific hamstring and adductor attachments:
*   A **transverse ridge** divides the tuberosity into an upper and a lower area.
*   **Upper Area:** Subdivided by an oblique ridge into a *superolateral area* and an *inferomedial area*.
*   **Lower Area:** Subdivided by a longitudinal ridge into an *outer area* and an *inner area*.

#### The Ramus of the Ischium
The ischial ramus extends anteromedially from the lower end of the body. It joins the inferior ramus of the pubis to form the conjoined **ischiopubic rami**, forming the inferior boundary of the obturator foramen.

> [!warning] Diagram Alert
> Posterior and lateral views of the hip bone highlighting the subdivisions of the ischial tuberosity, the ischial spine, and the lesser sciatic notch

### Important Attachments and Relations

| Structure | Anatomical Area | Attachments / Relations |
| :--- | :--- | :--- |
| **Ischial Tuberosity (Upper Area)** | Superolateral area | Origin of the *semimembranosus* muscle. |
| | Inferomedial area | Common origin for the *semitendinosus* and the long head of the *biceps femoris*. |
| **Ischial Tuberosity (Lower Area)** | Outer lower area | Origin of the hamstring part of the *adductor magnus*. |
| | Inner lower area | Covered by fibrofatty tissue and the ischial bursa (supports body weight while sitting). |
| **Ischial Spine** | Margins and Surfaces | Gives attachment to the *sacrospinous ligament*, *gemellus superior*, *coccygeus*, and *levator ani* muscles. |
| | Posterior Relation | Crossed by the [[pudendal nerve]], internal pudendal vessels, and the nerve to the obturator internus. |
| **Ischiopubic Rami** | Inferior aspect | Provides attachment for the *crus of penis/clitoris*, *ischiocavernosus*, and *superficial transversus perinei* muscles. |

> **Mnemonic for structures crossing the Ischial Spine (from medial to lateral):**
> **PIN** 
> **P** - **P**udendal nerve
> **I** - **I**nternal pudendal vessels
> **N** - **N**erve to obturator internus

### Clinical Anatomy

*   **Weaver's Bottom (Ischial Bursitis):** The inner lower area of the ischial tuberosity is covered by a bursa. Prolonged sitting on hard surfaces (historically common among weavers) causes friction and inflammation of this bursa, a clinical condition termed "Weaver's bottom".
*   **Pudendal Nerve Block:** The ischial spine serves as a crucial bony landmark during vaginal delivery to administer a pudendal nerve block. The anaesthetic agent is injected near the ischial spine to anesthetize the perineum supplied by the pudendal nerve (S2, S3, S4).
*   **Avulsion Fractures:** Sudden, forceful contraction of the hamstring muscles (e.g., sprinting or hurdling) can cause an avulsion fracture of the ischial tuberosity, tearing the bone fragment away at the site of muscle origin.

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
