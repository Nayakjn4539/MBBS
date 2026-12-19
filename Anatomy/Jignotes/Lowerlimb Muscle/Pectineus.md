---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 884
---

# Pectineus

### Pectineus Muscle

The pectineus is a flat, quadrilateral muscle situated in the upper medial aspect of the thigh. It is clinically and anatomically significant because it is a **composite (or hybrid) muscle**, meaning it receives a dual nerve supply and functionally bridges two different muscular compartments of the lower limb.

#### Origin, Insertion, Nerve Supply, and Action

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | • Pecten pubis (pectineal line) <br> • Upper half of the pectineal surface of the superior ramus of the pubis <br> • Fascia covering the pectineus muscle |
| **Insertion** | Oblique line extending from the base of the Lesser trochanter to the upper part of the Linea aspera on the posterior surface of the proximal femur. |
| **Nerve Supply** | **Dual Nerve Supply:** <br> • *Anterior fibers:* [[Femoral nerve]] (L2, L3) <br> • *Posterior fibers:* Anterior division of the [[Obturator nerve]] (L2, L3) |
| **Action** | • **Flexion** of the thigh at the hip joint <br> • **Adduction** of the thigh at the hip joint |

#### Anatomical Relations and Location
*   **Compartment:** Although structurally situated between the anterior and medial compartments of the thigh, it is primarily classified as a muscle of the medial (adductor) compartment.
*   **[[Femoral triangle]]:** The pectineus forms a significant portion of the medial floor of the femoral triangle, lying directly posterior to the femoral vessels.
*   **Superficial Relations:** Anteriorly, it is covered by the fascia lata and the femoral vessels.
*   **Deep Relations:** It lies anterior to the adductor brevis and the anterior division of the obturator nerve.
*   **Lateral Relation:** The psoas major muscle lies immediately lateral to the pectineus.
*   **Medial Relation:** The adductor longus muscle is positioned directly medial to the pectineus.

#### Clinical and Surgical Significance
*   **Hybrid Muscle Character:** Because of its embryological development bridging the flexor and adductor musculature, a lesion to either the femoral or obturator nerve will cause only partial weakness rather than complete paralysis of the pectineus. 
*   **Vascular Landmark:** The muscle serves as a critical surgical landmark in the groin. The deep artery of the thigh (profunda femoris artery) courses posteriorly between the pectineus and adductor longus muscles.

#### Mnemonic
To remember the unique dual nature of the Pectineus:
**P**ectineus is a **P**eculiar muscle!
It takes a **PAIR** of Nerves: Femoral & Obturator.
It does a **PAIR** of Actions: Flexion & Adduction.

> [!warning] Diagram Alert
> anterior view of the upper thigh showing the origin and insertion of the pectineus muscle and its position forming the floor of the femoral triangle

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
