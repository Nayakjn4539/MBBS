---
status: pending
tags: []
subject: Pediatrics
topic: Development
up: 18
---

# Gross motor development

### Principles of Gross Motor Development

Gross motor development involves the maturation of large muscle groups to attain locomotion and the ability to perform complex motor tasks. It follows fundamental biological laws:
*   **Cephalocaudal progression**: Control develops from head to toe. For example, head control precedes trunk control (sitting), which in turn precedes the use of lower limbs (standing and walking).
*   **Disappearance of primitive reflexes**: The attainment of voluntary motor milestones requires that relevant primitive reflexes disappear. For instance, the asymmetric tonic neck reflex must vanish before a child can successfully execute rolling over.
*   **Mass to specific activity**: Initial disorganized mass movements are gradually replaced by specific, purposeful actions. 

> [!warning] Diagram Alert
> flowchart showing the cephalocaudal progression of motor milestones from head control to independent walking

### Sequence of Gross Motor Milestones

#### 1. Head Control and Early Posture (Newborn to 3 Months)
*   **Newborn (0-4 weeks)**: Exhibits complete head lag when pulled from a supine to a sitting position. The back is completely rounded.
*   **8 weeks (2 months)**: Minimal head lag. In ventral suspension, the child can hold the head in line with the trunk. In the prone position, the infant can lift the face up to 45 degrees.
*   **12 weeks (3 months)**: Achieves neck holding (partial head control). In ventral suspension, the head is held above the level of the back. In the prone position, the child lifts the head and chest off the surface, bearing weight on the forearms.

#### 2. Rolling and Sitting (4 to 8 Months)
*   **4 to 5 months**: Demonstrates complete head control. The child learns rolling over (usually from front to back first, then back to front). 
*   **5 months**: Sits with support, often demonstrating anterior propping (leaning forward on hands).
*   **6 months**: Achieves tripod sitting (sitting with own support). When made to stand, the infant bears almost their entire weight and bounces actively.
*   **8 months**: Achieves sitting without support with a straight back.

#### 3. Crawling, Creeping, and Standing (8 to 12 Months)
*   **8 months**: Begins crawling (movement with the abdomen resting on the ground).
*   **9 months**: Pulls to stand (stands holding onto furniture for support).
*   **10 months**: Begins creeping (movement on hands and knees with the abdomen off the ground).
*   **10 to 11 months**: Exhibits cruising (walking sideways while holding onto furniture). The child can pivot while sitting to reach an object.
*   **12 months**: Achieves independent standing and may start to walk with one hand held. Displays the bear walk (walking on all fours with straight knees).

#### 4. Walking and Running (15 to 18 Months)
*   **15 months**: Achieves independent walking (walks alone, though may fall easily). Can creep upstairs.
*   **18 months**: Begins running and can explore drawers. Can walk upstairs while a hand is held.

#### 5. Advanced Motor Skills (2 to 5 Years)
*   **2 years**: Can walk up and downstairs using two feet per step. Can jump with both feet.
*   **3 years**: Rides a tricycle. Can walk upstairs with alternating feet (one foot per step).
*   **4 years**: Hops on one foot. Can walk downstairs with alternating feet.
*   **5 years**: Demonstrates skipping and can catch a ball reliably.

### Summary Table of Key Gross Motor Milestones

| Age | Milestone Attained |
| :--- | :--- |
| **3 months** | Neck holding |
| **5 months** | Rolling over |
| **6 months** | Tripod sitting (sitting with own support) |
| **8 months** | Sitting without support, crawling |
| **9 months** | Pulls to stand (stands with support) |
| **10 months** | Creeping (abdomen off ground) |
| **12 months** | Independent standing, walks with one hand held |
| **15 months** | Independent walking |
| **18 months** | Running |
| **2 years** | Walks stairs with 2 feet/step, jumps |
| **3 years** | Rides tricycle, alternate feet going upstairs |
| **4 years** | Hops on one foot, alternate feet going downstairs |
| **5 years** | Skipping |

> **Mnemonic for Stair Climbing and Advanced Locomotion:**
> *   **2** years: **2** feet per step.
> *   **3** years: **3**-wheel ride (tricycle), alternate feet **UP** the stairs.
> *   **4** years: **4**-legged hop (hop on 1 foot), alternate feet **DOWN** the stairs.

### Red Flag Signs (Indicators of Developmental Delay)

Failure to reach specific key milestones at the upper limit of the normal age range necessitates prompt neurological and developmental evaluation. Major red flags include:
*   **6 months**: Complete lack of head control.
*   **10 months**: Inability to sit without support.
*   **12 months**: Inability to stand with assistance.
*   **18 months**: Inability to walk independently.
*   **Any age**: Persistent primitive reflexes beyond 6 months, strong early handedness before 18 months (suggestive of spastic hemiplegia or [[cerebral palsy]]), or loss/regression of previously acquired motor milestones (suggestive of neurodegenerative disorders).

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
