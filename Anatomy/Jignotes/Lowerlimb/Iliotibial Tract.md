---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 766
---

# Iliotibial Tract

The iliotibial tract (also known as the iliotibial band) is a specialized, tough fibrous sheath in the lower limb. It represents a modification of the [[Fascia lata]] (the deep fascia of the thigh), which becomes thickened on its lateral aspect to form a distinct, 5 cm wide band.

> [!warning] Diagram Alert
> lateral view of the thigh showing the iliotibial tract extending from the ilium to the lateral condyle of the tibia with the insertions of the tensor fasciae latae and gluteus maximus muscles

#### Attachments
The tract runs vertically along the lateral aspect of the thigh, anchoring the pelvis to the leg. 

*   **Superior Attachments (Origin):** Proximally, the iliotibial tract splits into two distinct laminae (layers) that encompass the muscles inserting into it:
    *   *Superficial lamina:* Attaches to the tubercle of the iliac crest.
    *   *Deep lamina:* Blends with and attaches to the capsule of the hip joint.
*   **Inferior Attachment (Insertion):** Distally, the tract narrows and firmly attaches to a smooth area on the anterior surface of the lateral condyle of the tibia (commonly known as Gerdy's tubercle).

#### Muscle Insertions
Two important muscles of the gluteal region insert into the upper part of the iliotibial tract, securely sandwiched between its superficial and deep laminae. These muscles utilize the tract as a long aponeurotic tendon to act on the [[knee joint]].

| Muscle | Portion Inserted | Nerve Supply |
| :--- | :--- | :--- |
| **[[Gluteus maximus]]** | Superficial three-fourths (3/4) of the muscle fibers | Inferior gluteal nerve (L5, S1, S2) |
| **[[Tensor fasciae latae]]** | All muscle fibers | Superior gluteal nerve (L4, L5, S1) |

*Mnemonic to remember the muscles inserting into the tract:* **"Maximum Tense"** 
*   **Maximum** = Gluteus **Maximus**
*   **Tense** = **Tensor** fasciae latae

#### Functions
The iliotibial tract acts as a vital stabilizing guy-rope for the lower limb, especially during weight-bearing activities.
1.  **Knee Stabilization:** It stabilizes the knee joint both in full extension and in partial flexion.
2.  **Locomotion:** It is recruited constantly during walking and running to maintain the alignment of the lower limb.
3.  **Anti-Gravity Support:** When a person leans forward with slightly flexed knees, the tract serves as the principal support for the knee against the pull of gravity, preventing the knee from buckling.

#### Clinical Anatomy
**Iliotibial Band Contracture**
Pathological shortening or contracture of the iliotibial tract leads to characteristic postural deformities due to its crossing of both the hip and knee joints. 
*   *At the Hip Joint:* The thigh is pulled into **F**lexion, **AB**duction, and **E**xternal (**R**otation). 
    *   *Mnemonic:* **FABER** position.
*   *At the Knee Joint:* The knee is pulled into flexion accompanied by external (lateral) rotation of the tibia.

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
