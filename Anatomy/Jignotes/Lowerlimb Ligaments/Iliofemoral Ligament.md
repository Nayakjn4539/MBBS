---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 810
---

# Iliofemoral Ligament

The iliofemoral ligament, commonly referred to as the **inverted Y-shaped ligament of Bigelow**, is located anteriorly over the [[hip joint]]. It is recognized as one of the thickest and strongest ligaments in the human body. 

#### Shape and Structure
*   **Overall Shape:** It is a broadly *triangular* or *inverted Y-shaped* fibrous band.
*   **Fiber Arrangement:** The structural integrity of the ligament is primarily derived from its borders. The **upper oblique** and **lower vertical** fibers form thick, highly resilient, and strong bands. In contrast, the **middle fibers** lying between these two robust bands are relatively thin and weak.

#### Attachments
The attachments of the iliofemoral ligament establish the anterior limits of the hip joint capsule.

| Part of Ligament | Bony Attachment |
| :--- | :--- |
| **Apex (Proximal)** | Attached to the rough lower half of the anterior inferior iliac spine (AIIS). |
| **Base (Distal)** | Spans across the anterior aspect of the proximal femur, attaching to the intertrochanteric line. |
| **Upper Band** | Attaches to the upper part of the intertrochanteric line (and its associated proximal tubercle). |
| **Lower Band** | Attaches to the lower part of the intertrochanteric line (and its associated distal tubercle). |

#### Anatomical Relations
*   **Inferomedial Relation:** The distal portion of the [[pubofemoral ligament]] merges with the anteroinferior part of the joint capsule and the lower vertical band of the iliofemoral ligament.
*   **Deep Relation:** The distal attachment of the posterior [[ischiofemoral ligament]] spirals to the greater trochanter, lying *deep* to the iliofemoral ligament.

#### Function and Biomechanics
*   **Postural Support:** By bridging the anterior aspect of the hip joint, its primary role is to restrict extreme extension. It firmly **prevents the trunk from falling backwards** when a person is in the upright standing posture. 
*   **Joint Stability:** The tension in the iliofemoral ligament contributes significantly to the maximal stability of the hip joint when it is fully extended.

***

**Mnemonic!**
To remember its clinical name, shape, and function: **"Big Y prevents the sky!"**
*   **Big**: **Big**elow's ligament.
*   **Y**: Inverted **Y** shape.
*   **Prevents the sky**: Prevents the trunk from falling backward (looking at the sky) during standing.

***

> [!warning] Diagram Alert
> Anterior view of the bony pelvis and proximal femur showing the inverted Y-shaped iliofemoral ligament attaching from the anterior inferior iliac spine to the intertrochanteric line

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
