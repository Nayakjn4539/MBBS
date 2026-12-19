---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 873
---

# Superficial Peroneal Nerve

### Origin and Root Value
The superficial peroneal nerve (also known as the superficial fibular nerve) is the smaller terminal branch of the [[common peroneal nerve]]. 
*   **Root Value:** It derives its fibers from the ventral primary rami of L4, L5, and S1 segments of the spinal cord. 

### Course and Relations
*   **Beginning:** It arises in the substance of the [[peroneus longus]] muscle, positioned lateral to the neck of the fibula.
*   **Leg (Muscular Course):** It descends within the lateral compartment of the leg, initially lying deep to the peroneus longus. As it courses distally, it runs between the peroneus longus and peroneus brevis muscles. 
*   **Leg (Fascial Course):** In the middle one-third of the leg, it descends in a groove between the peroneus brevis and the extensor digitorum longus, remaining under the cover of the [[deep fascia]].
*   **Termination:** At the junction of the upper two-thirds and lower one-third of the leg, the nerve pierces the deep fascia to become superficial. It then descends onto the dorsum of the foot, where it divides into its medial and lateral terminal branches.

> [!warning] Diagram Alert
> Course and distribution of the superficial peroneal nerve showing its motor branches in the lateral leg and cutaneous branches on the dorsum of the foot

### Branches and Distribution

| Branch Type | Structures Supplied |
| :--- | :--- |
| **Muscular (Motor)** | Peroneus longus and peroneus brevis muscles. |
| **Cutaneous (Sensory) - Main Trunk** | Skin over the lower one-third of the lateral side of the leg. |
| **Cutaneous - Medial Terminal Branch** | Crosses the ankle and divides into two dorsal digital nerves to supply the medial side of the big toe, and the adjoining sides of the second and third toes. |
| **Cutaneous - Lateral Terminal Branch** | Divides into two dorsal digital nerves to supply the adjoining sides of the third and fourth toes, and the fourth and fifth toes. |
| **Communicating** | Medial branch communicates with saphenous and deep peroneal nerves; lateral branch communicates with the sural nerve. |

*Note: The nerve supplies the greater part of the dorsum of the foot, except for the first interdigital cleft (supplied by the deep peroneal nerve), the medial border (supplied by the saphenous nerve), and the lateral border (supplied by the sural nerve). The nail beds are also spared, as they are innervated by the plantar nerves.*

### Applied Clinical Anatomy
*   **Motor Deficit:** Injury to the superficial peroneal nerve causes paralysis of the peroneus longus and peroneus brevis muscles. 
*   **Loss of Movement:** Because these muscles are the primary evertors, their paralysis results in the loss of eversion of the foot at the [[subtalar joint]]. 
*   **Sensory Deficit:** Damage leads to a distinct sensory loss over the lower one-third of the lateral leg and the majority of the dorsum of the foot.
*   **Entrapment Neuropathy:** The nerve can become entrapped exactly where it penetrates the deep fascia of the leg in its distal third, leading to localized pain and paresthesia.
*   **Compartment Syndrome:** It may be compressed in cases of lateral compartment syndrome of the leg.

**Mnemonic for Superficial Peroneal Nerve:**
**S P E L L**
**S**uperficial **P**eroneal nerve supplies the **E**vertors (peroneus longus & brevis) of the **L**ateral **L**eg.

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
