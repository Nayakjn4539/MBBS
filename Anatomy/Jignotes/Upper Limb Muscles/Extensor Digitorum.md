---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 399
---

# Extensor Digitorum

The Extensor Digitorum is a prominent muscle located in the superficial layer of the posterior compartment of the forearm. It acts as the principal extensor of the medial four digits.

#### Origin
*   **Main Attachment:** Arises from the lateral epicondyle of the humerus via the common extensor tendon.
*   **Additional Attachments:** Also originates from the adjacent [[intermuscular septa]] and the overlying antebrachial fascia.

#### Course and Relations
*   The muscle belly courses distally along the posterior aspect of the forearm.
*   In the distal third of the forearm, the muscle divides into four distinct tendons.
*   These four tendons pass through the **fourth compartment** deep to the [[extensor retinaculum]] of the wrist joint.
*   Within this compartment, the tendons share a common synovial sheath with the tendon of the [[extensor indicis]].
*   As the tendons diverge across the dorsum of the hand toward the index, middle, ring, and little fingers, adjacent tendons are interconnected by obliquely placed fibrous bands known as the juncturae tendinae (intertendinous connections). These connections restrict independent extension of individual fingers (especially the ring finger).

> [!warning] Diagram Alert
> Posterior view of the forearm and hand highlighting the origin, belly, and four diverging tendons of the extensor digitorum, including the juncturae tendinae on the dorsum of the hand

#### Insertion
*   The four tendons insert into the medial four digits (digits 2 through 5).
*   Over the dorsal aspect of the [[metacarpophalangeal joints]] and proximal phalanges, each tendon flattens to form a complex fibrous aponeurosis called the [[dorsal digital expansion]] (or extensor expansion).
*   The expansion receives contributions from the tendons of the lumbrical muscles and interosseous muscles.
*   The dorsal digital expansion eventually splits into three functional parts:
    *   **One Central Slip:** Inserts into the base of the middle phalanx.
    *   **Two Lateral Slips:** Converge and insert into the base of the distal phalanx.

#### Nerve Supply
*   Innervated by the [[posterior interosseous nerve]] (C7, C8), which is the deep branch of the [[radial nerve]].

#### Arterial Supply
*   Blood supply is primarily derived from the [[posterior interosseous artery]] and the radial recurrent artery, which are branches of the ulnar artery and radial artery systems respectively.

#### Actions
*   **Primary Action:** Extends the medial four digits at the metacarpophalangeal joints and both the proximal and distal [[interphalangeal joints]].
*   **Secondary Action:** Acts as a synergistic extensor of the wrist joint.
*   Through the juncturae tendinae, it ensures coordinated extension of the fingers and aids in maintaining optimal tension for the lumbrical muscles and interosseous muscles.

#### Clinical Anatomy
*   **Testing the Muscle:** The physician instructs the patient to keep the wrist joint in a neutral position and actively extend the fingers against resistance. The tendons of the Extensor Digitorum become prominently visible and palpable on the dorsum of the hand.
*   **Radial Nerve Palsy:** Damage to the radial nerve (such as from a fracture of the humeral shaft in the radial groove) paralyzes the Extensor Digitorum and other extensor muscles, leading to the characteristic clinical presentation of wrist drop and an inability to actively extend the fingers at the metacarpophalangeal joints.
*   **Mallet Finger:** Disruption or avulsion of the lateral slips of the extensor expansion at their insertion on the distal phalanx leads to an inability to extend the distal interphalangeal joint, causing the tip of the finger to remain flexed.

| Muscle Feature | Description |
| :--- | :--- |
| **Compartment** | Superficial layer of the posterior compartment of the forearm |
| **Origin** | Lateral epicondyle of the humerus |
| **Insertion** | Extensor expansion of medial four digits |
| **Innervation** | Posterior interosseous nerve |
| **Action** | Extension of fingers 2-5 and wrist joint |

*Mnemonic for Extensor Retinaculum Compartment IV Contents:*
**"Four has Four plus One"**
The **4th** compartment contains the **4** tendons of Extensor Digitorum plus **1** tendon of Extensor Indicis (along with the posterior interosseous nerve and anterior interosseous artery).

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
