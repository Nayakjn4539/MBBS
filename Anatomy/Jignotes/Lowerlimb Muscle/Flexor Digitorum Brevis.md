---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 914
---

# Flexor Digitorum Brevis

The **flexor digitorum brevis** is the central muscle of the first (superficial) layer of the sole of the foot. It lies immediately deep to the thick central part of the [[plantar aponeurosis]] and serves as a major dynamic stabilizer of the foot during locomotion. 

> [!warning] Diagram Alert
> illustration showing the plantar aspect of the foot focusing on the first layer of muscles with flexor digitorum brevis centrally placed and its tendons splitting at the phalanges

#### Anatomical Attachments

The muscle belly traverses the central compartment of the plantar foot and exhibits a highly specific mode of insertion that allows the long flexor tendons to reach the distal phalanges.

*   **Origin:** 
    *   The medial process (tubercle) of the calcaneal tuberosity.
    *   The deep surface of the central portion of the plantar aponeurosis.
    *   The medial and lateral intermuscular septa that separate it from adjacent muscles.
*   **Insertion:** 
    *   The muscle belly travels anteriorly and divides into four distinct tendons destined for the lateral four toes (toes 2 through 5). 
    *   As each tendon approaches the base of the proximal phalanx, it splits into two lateral slips. 
    *   This split creates a tendinous tunnel (hiatus) which allows the corresponding tendon of the *flexor digitorum longus* to pass through and continue towards the distal phalanx. 
    *   After allowing the long flexor tendon to pass, the two slips of the flexor digitorum brevis reunite, partially decussate, and insert into the margins (sides) of the shaft of the middle phalanx of the lateral four toes.

#### Neurovascular Supply

*   **Nerve Supply:** It is innervated by the Medial plantar nerve (root values S2, S3), which is the larger of the two terminal branches of the tibial nerve. 
*   **Blood Supply:** Primarily receives arterial blood from the medial plantar artery and branches of the lateral plantar artery.

#### Actions and Functions

*   **Primary Action:** Flexes the proximal and middle phalanges of the lateral four toes at the metatarsophalangeal and proximal interphalangeal joints.
*   **Postural Function:** It acts as an active bowstring, pulling the anterior and posterior pillars of the foot together, thereby helping to support and maintain the [[medial longitudinal arch]] of the foot.

#### Summary Table: Flexor Digitorum Brevis

| Feature | Anatomical Detail |
| :--- | :--- |
| **Layer** | First (superficial) layer of the plantar foot |
| **Origin** | Medial tubercle of calcaneum, plantar aponeurosis, intermuscular septa |
| **Insertion** | Middle phalanges of the lateral four toes (via split tendons) |
| **Nerve Supply** | Medial plantar nerve |
| **Action** | Flexes the lateral four toes; maintains longitudinal arches of the foot |

#### Morphological Note
The structural arrangement of the flexor digitorum brevis in the lower limb is perfectly homologous to the *flexor digitorum superficialis* muscle in the upper limb (hand), which similarly splits to allow the deep flexor tendons to pass through.

#### Easy-to-Remember Mnemonics

**1. First Layer of the Sole:**
Think of the phrase: "**A**lways **F**oot **A**bductors!"
*   **A**bductor hallucis
*   **F**lexor digitorum brevis (the only flexor centrally located)
*   **A**bductor digiti minimi

**2. Muscles supplied by the Medial Plantar Nerve:**
Think of the word **LAFF** to remember the four intrinsic muscles it innervates:
*   **L** - First **L**umbrical
*   **A** - **A**bductor hallucis
*   **F** - **F**lexor digitorum brevis
*   **F** - **F**lexor hallucis brevis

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
