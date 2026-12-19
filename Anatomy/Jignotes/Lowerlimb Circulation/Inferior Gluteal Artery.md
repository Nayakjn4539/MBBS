---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 840
---

# Inferior Gluteal Artery

The inferior gluteal artery is the largest terminal branch of the anterior division of the [[internal iliac artery]]. It is the principal artery supplying the lower part of the gluteal region and plays a vital role in the collateral circulation of the lower limb.

#### Origin and Course
*   **Origin:** It arises from the anterior trunk of the internal iliac artery within the lesser pelvis.
*   **Exit from Pelvis:** It leaves the pelvis by passing through the greater sciatic foramen.
*   **Relation to Piriformis:** It emerges *below* the piriformis muscle to enter the gluteal region.
*   **Topographical Relations:** As it enters the gluteal region, it is accompanied by the inferior gluteal nerve, the internal pudendal vessels, and the [[sciatic nerve]].

> [!warning] Diagram Alert
> course and branches of the inferior gluteal artery in the gluteal region

#### Branches and Distribution
The inferior gluteal artery gives off several branches to supply the surrounding soft tissues, bones, and nerves. 

1.  **Muscular branches:** Supplies the massive [[gluteus maximus]] muscle and all the deeper muscles situated below the piriformis (e.g., obturator internus, gemelli, quadratus femoris).
2.  **Cutaneous branches:** Pierce the gluteus maximus to supply the skin over the buttock and the posterior aspect of the thigh.
3.  **Articular branch:** A small vessel that supplies the hip joint.
4.  **Coccygeal branch:** Pierces the sacrotuberous ligament to supply the skin and muscular tissue over the posterior surface of the coccyx.
5.  **Arteria comitans nervi ischiadici (Artery to the Sciatic Nerve):** A long, thin branch that runs on or within the substance of the sciatic nerve. It represents the persistence of the primitive *axial artery* of the lower limb.
6.  **Anastomotic branches:** Takes part in the crucial anastomotic networks around the hip joint (Cruciate and Trochanteric anastomoses).

**Mnemonic to remember the branches:**
**M**any **A**natomists **C**an **C**all **A**rteries **A**ccurately
*   **M**uscular
*   **A**rticular
*   **C**utaneous
*   **C**occygeal
*   **A**rteria comitans nervi ischiadici
*   **A**nastomotic

#### Major Anastomoses
The inferior gluteal artery is a crucial component of two major anastomotic networks around the proximal femur, which act as collateral bypasses if the external iliac or femoral arteries are occluded.

| Anastomosis | Location | Arteries Involved |
| :--- | :--- | :--- |
| **Cruciate Anastomosis** | Posterior aspect of the femur, at the level of the lesser trochanter. | 1. Descending branch of the **Inferior Gluteal Artery** <br> 2. Transverse branch of Medial Circumflex Femoral Artery <br> 3. Transverse branch of Lateral Circumflex Femoral Artery <br> 4. Ascending branch of the 1st Perforating Artery |
| **Trochanteric Anastomosis** | Near the trochanteric fossa of the greater trochanter. | 1. Descending branch of the **Inferior Gluteal Artery** <br> 2. Descending branch of Superior Gluteal Artery <br> 3. Ascending branch of Medial Circumflex Femoral Artery <br> *(Sometimes lateral circumflex femoral also contributes)* |

#### Clinical and Applied Anatomy
*   **Collateral Circulation:** In cases of gradual occlusion (e.g., atherosclerosis) or surgical ligation of the femoral or external iliac artery, the anastomotic connections of the inferior gluteal artery (via cruciate and trochanteric networks) rapidly enlarge. This bypass mechanism ensures continuous arterial supply to the lower limb, preventing ischemia.
*   **Axial Artery Remnant:** The tiny artery to the sciatic nerve (*arteria comitans nervi ischiadici*) is an embryological remnant of the primary axial artery that originally supplied the entire lower limb bud during fetal development. Occasionally, it persists as a large vessel, replacing the femoral artery's primary function in supplying the leg.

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
