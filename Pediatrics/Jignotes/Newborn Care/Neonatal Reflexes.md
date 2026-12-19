---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 106.9
Date: 2026-04-24
Time: 11:22
video link:
---
| Neonatal Reflex | How to Elicit | What is Observed | How it Changes with Age |
| :--- | :--- | :--- | :--- |
| **Moro Reflex** | The baby is held supine, the head is flexed to 45 degrees, and then suddenly dropped by 30 degrees. A loud noise can also be used. | The infant abducts and extends the upper limbs and opens the hands, followed by slower adduction and flexion, and may cry. | Appears around 28–32 weeks of gestation, is present at birth, peaks in the first month, and disappears by 3–4 months of age. |
| **Rooting Reflex** | The angle of the baby's mouth or cheek is gently stroked or stimulated. | The baby turns their head toward the stimulated side to locate the touch and attempts to suck. | Appears around 32 weeks of gestation, is present at birth, and disappears by 4 months of age. |
| **Sucking Reflex** | The roof of the baby's mouth or the angle of the mouth is touched by a finger or teat. | The baby sucks at the object placed in the mouth. | Develops around 32 weeks of gestation and is present at birth. |
| **Asymmetrical Tonic Neck Reflex (ATNR)** | The baby's head is turned to one side. | The ipsilateral arm and leg extend, while the contralateral limbs flex. | Appears around 35 weeks of gestation or 1 month after birth, is strong between 2–3 months, and disappears by 6 months of age. |
| **Symmetrical Tonic Neck Reflex (STNR)** | The head of a kneeling infant is raised or flexed. | When the head is raised, the arms flex and legs extend (howling dog posture); when the head is flexed, the arms extend and legs flex. | This reflex must disappear before the child starts crawling. |
| **Palmar Grasp** | A finger is placed on the palmar surface of the baby's fingers, or the back of the hand is stroked and a finger placed in the palm. | The baby grasps the finger strongly enough that they can be pulled into a sitting position. | Appears around 28 weeks of gestation and disappears by 3–4 months of age. |
| **Plantar Grasp** | Firm pressure is applied or a finger is placed in the central part of the sole of the foot. | The baby's toes flex downwards. | Appears around 32 weeks of gestation and disappears by 4 to 8 months of age. |
| **Crossed Extensor Reflex** | One leg is held extended at the knee, and firm pressure is applied to the sole of that foot. | The free leg flexes, abducts, and then adducts, as if attempting to push the stimulus away. | It normally disappears by 1 month of age. |
| **Placing Reflex** | The anterior aspect of the tibia or ulna is brought against the edge of a table. | The child lifts the leg or arm up to step onto the table. | Present at birth in full-term babies weighing over 1800 g. |
| **Walking / Stepping Reflex** | The baby is held upright over a table so that the soles of the feet touch the firm surface. | The baby's legs perform alternate flexion and extension, simulating walking strides. | Present at birth and disappears by 5–6 weeks or up to 4 months of age. |
| **Galant Reflex** | The child is held in ventral suspension, and the back lateral to the spine is stimulated. | The trunk incurves toward the side of the stimulus. | Present in term neonates at birth and disappears around 1 month of age. |
| **Perez Reflex** | The child is held in ventral suspension, and pressure is applied on the back from the sacrum toward the head. | The infant flexes the arms and legs, extends the neck, and cries. | Present in the neonatal period. |
| **Landau Reflex** | The child is held in ventral suspension. | The head, spine, and legs extend; when the head is depressed, the hips, knees, and elbows flex. | Appears at around 3 months of age and disappears by about 1 year of age. |
| **Parachute Reflex** | The child is held in ventral suspension and suddenly lowered toward a couch. | The arms extend forward as if to protect the body from falling. | Appears at 6–9 months of age and persists lifelong. |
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
