---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 908
---

# Fibularis Brevis

### Fibularis Brevis (Peroneus Brevis) Muscle

**Compartment:** Lateral (peroneal) compartment of the leg.

#### Origin
*   **Lower two-thirds** of the lateral surface of the shaft of the fibula.
*   Adjacent anterior and posterior intermuscular septa of the leg.

#### Insertion
*   The muscle fibers form a tendon that runs distally and attaches to the **tuberosity on the lateral side of the base of the fifth metatarsal bone**.

#### Nerve Supply
*   **Superficial fibular nerve** (also known as the superficial peroneal nerve), with root values **L5, S1**.

#### Blood Supply
*   **Fibular (peroneal) artery** (via perforating branches that pierce the posterior intermuscular septum).
*   **Anterior tibial artery** branches. 

#### Actions
*   **Eversion of the foot:** Acts at the subtalar and transverse tarsal joints to tilt the sole of the foot outwards.
*   **Plantar flexion of the ankle:** Acts as a weak synergist to the calf muscles.
*   **Arch Support:** Helps maintain the lateral longitudinal arch of the foot.

---

#### Anatomical Course and Relations
*   **Muscle Belly:** Lies deep to the fibularis longus muscle in the lateral compartment of the leg.
*   **Tendon Pathway:** The tendon descends and passes *posterior* (behind) the lateral malleolus of the fibula. 
*   **Retinacula:** It is held tightly in place by the superior and inferior fibular (peroneal) retinacula. 
*   **Synovial Sheath:** It shares a common synovial sheath with the fibularis longus tendon behind the lateral malleolus. 
*   **Calcaneal Relation:** After passing the lateral malleolus, the tendon courses forwards *above* the fibular trochlea (peroneal tubercle) on the lateral surface of the calcaneus before inserting into the metatarsal base.

---

> [!warning] Diagram Alert
> lateral view of the leg showing the origin on the lower fibula, the tendon coursing behind the lateral malleolus, and its insertion at the base of the fifth metatarsal

---

#### Summary Table of Attachments and Innervation

| Feature | Description |
| :--- | :--- |
| **Origin** | Lower 2/3 of the lateral surface of the fibular shaft |
| **Insertion** | Tuberosity at the base of the 5th metatarsal bone |
| **Nerve Supply** | Superficial fibular (peroneal) nerve (L5, S1) |
| **Main Actions** | Eversion of the foot; weak plantar flexion of the ankle |

---

#### Mnemonics for Fibularis Brevis

> **"Brevis to the Base"**
> Fibularis **Brevis** is shorter (originates lower down the fibula) and goes straight to the **Base** of the 5th metatarsal, whereas the Longus goes all the way under the foot.

> **"PEP Step"** (For the functions of the lateral compartment muscles)
> **P**lantarflexion 
> **E**version
> **P**eroneal (Fibular) nerve

---

#### Clinical Anatomy
*   **Avulsion Fracture of the Fifth Metatarsal:** Also known as a "Dancer's fracture" or "Pseudo-Jones fracture." A sudden, forceful inversion of the foot while it is plantar flexed can cause the strong tendon of the fibularis brevis to tear off (avulse) the tuberosity at the base of the fifth metatarsal.
*   **Tenosynovitis:** The common synovial sheath shared by the fibularis brevis and longus behind the lateral malleolus can become inflamed due to repetitive stress, causing pain and swelling on the posterolateral aspect of the ankle.
*   **Nerve Injury:** Lesions or entrapment of the superficial fibular nerve will lead to weakness or loss of active eversion of the foot, often resulting in a partially inverted foot posture.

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
