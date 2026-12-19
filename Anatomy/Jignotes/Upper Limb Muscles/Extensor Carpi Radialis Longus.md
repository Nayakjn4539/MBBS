---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 397
---

# Extensor Carpi Radialis Longus

The extensor carpi radialis longus is a prominent, fusiform muscle located in the superficial layer of the posterior compartment of the forearm. It is functionally and topographically associated with the lateral aspect of the forearm and is a key component of the mobile wad of Henry. 

#### Attachments
*   **Origin:** It arises from the lower one-third of the lateral supracondylar ridge of the [[humerus]] and the adjacent [[lateral intermuscular septum]].
*   **Insertion:** The long tendon travels distally to insert into the dorsal surface of the base of the second metacarpal bone.

#### Nerve and Blood Supply
*   **Nerve Supply:** It is innervated directly by the main trunk of the [[radial nerve]] (root values **C6, C7**). *Note:* It receives its innervation just above the [[elbow joint]], before the radial nerve divides into its superficial and deep branches.
*   **Blood Supply:** It is primarily supplied by the radial recurrent artery (a branch of the radial artery).

#### Actions
*   **Wrist Extension:** Acts as a powerful extensor of the wrist joint (radiocarpal joint).
*   **Wrist Abduction:** Works synergistically with the [[flexor carpi radialis]] to abduct (radially deviate) the hand at the wrist joint.
*   **Synergist Action:** It acts as a crucial synergist during the clenching of a fist. By extending the wrist, it prevents the wrist from flexing under the pull of the long finger flexors, allowing the long flexor tendons to operate with maximum efficiency.

#### Anatomical Relations and Topography
*   **Extensor Retinaculum:** The tendon of the extensor carpi radialis longus, alongside the [[extensor carpi radialis brevis]], passes through the **second compartment** deep to the [[extensor retinaculum]] of the wrist.
*   **Mobile Wad of Henry:** Along with the [[brachioradialis]] and extensor carpi radialis brevis, it forms a fleshy, palpable prominence on the lateral side of the proximal forearm known as the mobile wad.
*   **Distal Course:** In the distal third of the forearm, its tendon is crossed superficially by the outcropping muscles of the thumb: the [[abductor pollicis longus]] and [[extensor pollicis brevis]].

> [!warning] Diagram Alert
> Posterior view of the forearm showing the origin of the extensor carpi radialis longus from the lateral supracondylar ridge of the humerus, its descent, and its insertion on the base of the second metacarpal bone

#### Clinical Testing
To test the integrity of the extensor carpi radialis longus, the patient is asked to extend and abduct the wrist against resistance while the forearm is fully pronated. The muscle belly and its tendon can be easily seen and palpated on the lateral aspect of the upper forearm and the wrist, respectively.

#### Mnemonics & Quick Review

**Radial Nerve Supply (Simplified) - "BEST" Muscles**
The radial nerve main trunk directly supplies the **BEST** muscles before its division:
*   **B**rachioradialis
*   **E**xtensors (specifically extensor carpi radialis longus)
*   **S**upinator
*   **T**riceps brachii

| Feature | Description |
| :--- | :--- |
| **Muscle Group** | Superficial extensor of the forearm |
| **Origin** | Lower 1/3 of the lateral supracondylar ridge of the humerus |
| **Insertion** | Base of the second metacarpal bone (dorsal surface) |
| **Innervation** | Radial nerve (C6, C7) |
| **Primary Actions** | Extension and abduction of the wrist joint |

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
