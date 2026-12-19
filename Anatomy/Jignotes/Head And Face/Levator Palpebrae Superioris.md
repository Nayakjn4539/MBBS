---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1081
---
# Levator Palpebrae Superioris

### Muscle Overview and Function
The levator palpebrae superioris is an extraocular muscle situated within the roof of the orbit. As its name implies, its primary and only function is the elevation of the upper eyelid, acting as a movable curtain to expose the cornea and keep it clear for vision.

> [!warning] Diagram Alert
> sagittal section of the orbit showing the origin course and bipartite insertion of the levator palpebrae superioris into the upper eyelid

### Origin, Course, and Insertion
The muscle has a short tendon of origin deep within the apex of the orbit and travels anteriorly, lying immediately superior to the superior rectus muscle. As it approaches the upper eyelid, its flat tendon splits into two distinct lamellae (layers), which have fundamentally different structural characteristics and insertion points.

| Lamella / Part | Muscular Characteristics | Insertion Point |
| :--- | :--- | :--- |
| **Superior Lamella** | Consists of voluntary skeletal muscle fibers. | Inserts into the anterior surface of the superior tarsus and directly into the skin of the upper eyelid. |
| **Inferior Lamella** | Consists of involuntary smooth muscle fibers. | Inserts into the upper margin of the superior tarsus and the superior conjunctival fornix. |

### Nerve Supply
Because of its unique bipartite structural composition, the levator palpebrae superioris receives a dual innervation from two entirely different nervous systems:

1. **Voluntary Component (Superior Lamella):** Innervated by the superior division of the Oculomotor nerve (Cranial Nerve III).
2. **Involuntary Component (Inferior Lamella):** Innervated by postganglionic **sympathetic fibers**.

### Anatomical Relations
* **Superior Rectus Muscle:** The levator palpebrae superioris runs directly above the superior rectus muscle throughout its longitudinal course in the orbit.
* **Lacrimal Gland:** As the broad tendon of the levator palpebrae superioris passes anteriorly, its lateral expansion indents the [[lacrimal gland]], physically dividing the gland into a larger, deeper orbital part and a smaller, superficial palpebral part.

### Clinical Anatomy

#### Ptosis (Drooping of the Upper Eyelid)
Damage to the innervation of the levator palpebrae superioris leads to an inability to elevate the upper eyelid, a clinical condition known as **ptosis**. The severity of the presentation depends precisely on which nerve is damaged:
* **Complete Ptosis:** Caused by a lesion of the Oculomotor nerve (CN III), which paralyzes the main voluntary skeletal muscle mass (superior lamella). 
* **Partial Ptosis:** Caused by a disruption of the cervical sympathetic pathway, which paralyzes the smaller smooth muscle component (inferior lamella). This is a hallmark sign of [[Horner's syndrome]], which also presents with miosis (constricted pupil), anhidrosis (lack of sweating), and enophthalmos.

> **Mnemonic to remember innervation and pathology:**
> **LPS** stands for **L**ifts **P**alpebrae **S**uperiorly. 
> It is powered by **3 Sympathies**:
> * **3** = Cranial Nerve **III** (Main voluntary lifter)
> * **Sympathies** = **Sympathetic** nervous system (Involuntary helper lifter)
> * Loss of either drops the lid (Ptosis)!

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
