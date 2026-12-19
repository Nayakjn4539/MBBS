---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 905
---

# Peroneus Brevis

### Peroneus Brevis Muscle

The **peroneus brevis** (also known as the *fibularis brevis*) is a fusiform muscle located in the lateral compartment of the leg. It lies directly deep to the overlying peroneus longus muscle. 

#### Origin
The muscle takes its origin from multiple sites on the lateral aspect of the lower leg:
*   The anterior half of the middle one-third of the lateral surface of the fibular shaft.
*   The entire lower one-third of the lateral surface of the fibula.
*   The adjacent anterior and posterior intermuscular septa of the leg.

#### Course and Insertion
*   **Course:** As the muscle descends, it forms a tendon that passes behind the lateral malleolus of the fibula, lying within a shared groove with the tendon of the peroneus longus. It passes deep to the superior and inferior peroneal retinacula.
*   **Insertion:** The tendon runs forward to insert into the lateral side of the base of the fifth metatarsal bone (specifically the tuberosity of the fifth metatarsal). 

#### Nerve Supply
*   It is innervated by the [[Superficial peroneal nerve]].
*   **Root Value:** L5, S1.

#### Actions
*   **Primary Action:** Acts as a powerful evertor of the foot at the subtalar and transverse tarsal joints.
*   **Secondary Action:** Assists in plantar flexion of the foot at the ankle joint.
*   It also plays a role in balancing the leg on the foot during standing and walking.

#### Summary Table of Peroneus Brevis

| Feature | Description |
| :--- | :--- |
| **Compartment** | Lateral (fibular) compartment of the leg |
| **Origin** | Lower 2/3rds of lateral surface of fibular shaft and intermuscular septa |
| **Insertion** | Lateral tubercle/base of the 5th metatarsal bone |
| **Nerve Supply** | Superficial peroneal nerve (L5, S1) |
| **Action** | Eversion of the foot and plantar flexion of the ankle |

#### Clinical Anatomy
*   **Superficial Peroneal Nerve Injury:** Paralysis of the peroneus brevis and peroneus longus occurs if the superficial peroneal nerve is injured. This clinically presents as a loss of the ability to evert the foot at the subtalar joint.
*   **Avulsion Fracture:** Sudden, forceful inversion of the foot can cause the strong tendon of the peroneus brevis to pull off (avulse) the tuberosity at the base of the fifth metatarsal.
*   **Tenosynovitis:** The tendon sheath shared by the peroneus brevis and longus beneath the peroneal retinacula can become inflamed, leading to peroneal tenosynovitis.

> **Mnemonic for the Lateral Compartment of the Leg:**
> **"SEV"**
> **S**uperficial peroneal nerve supplies the **E**vertors (Peroneus longus and brevis) which form the **V** shaped tendons behind the lateral malleolus. 

> [!warning] Diagram Alert
> lateral view of the leg showing the origin of peroneus brevis on the fibula and its tendinous insertion onto the base of the fifth metatarsal bone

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
