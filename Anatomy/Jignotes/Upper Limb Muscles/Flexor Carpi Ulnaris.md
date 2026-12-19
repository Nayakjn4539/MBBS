---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 390
---

# Flexor Carpi Ulnaris

> [!warning] Diagram Alert
> Anatomical illustration of the anterior forearm highlighting the origin, course, and insertion of the flexor carpi ulnaris muscle, along with the ulnar nerve passing between its two heads

#### Overview and Muscle Profile
The flexor carpi ulnaris is a superficial muscle of the anterior compartment of the forearm. It is a critical actuator for movements of the wrist joint and acts as an important anatomical landmark for the neurovascular structures traversing the medial side of the upper limb.

| Feature | Description |
| :--- | :--- |
| **Muscle Group** | Superficial group of the anterior compartment of the forearm |
| **Origin (Humeral Head)** | Medial epicondyle of the [[humerus]] (via the common flexor origin) |
| **Origin (Ulnar Head)** | Olecranon process and posterior border of the [[ulna]] |
| **Insertion** | Pisiform bone, extending to the hook of hamate and base of the fifth metacarpal |
| **Nerve Supply** | [[Ulnar nerve]] (Root values: C7, C8, T1) |
| **Actions** | Flexion and adduction (ulnar deviation) of the wrist joint |

#### Anatomical Breakdown
*   **Origin:** The muscle arises via two distinct heads:
    1.  *Humeral head*: Originates from the medial epicondyle of the humerus.
    2.  *Ulnar head*: Originates from the olecranon process and the posterior border of the ulna via a shared aponeurosis.
*   **Insertion:** The muscle fibers converge into a thick tendon that descends along the medial margin of the forearm. 
    *   It primarily inserts into the pisiform bone. 
    *   *Structural Note*: The [[pisiform]] is a sesamoid bone that develops inherently within the tendon of the flexor carpi ulnaris. 
    *   From the pisiform, the insertion is structurally continued to the hamate bone via the pisohamate ligament and to the base of the fifth metacarpal bone via the pisometacarpal ligament.

#### Important Anatomical Relations
*   **Neurovascular Pathway:** The ulnar nerve enters the forearm by passing directly *between* the humeral and ulnar heads of the flexor carpi ulnaris. This anatomical bottleneck is a potential site for nerve compression (commonly leading to cubital tunnel syndrome).
*   **Wrist Landmarks:** In the distal third of the forearm, the ulnar artery and ulnar nerve course immediately lateral to the tendon of the flexor carpi ulnaris. The tendon serves as an easily palpable clinical guide for locating the ulnar pulse near the wrist.
*   **Retinacular Relations:** The tendon passes superficial to the [[flexor retinaculum]] of the wrist, inserting into the pisiform before the deep structures enter the [[carpal tunnel]].

#### Functional Actions
*   **Wrist Flexion:** Acts synergistically with the [[flexor carpi radialis]] and [[palmaris longus]] to produce flexion of the wrist joint.
*   **Wrist Adduction:** Acts synergistically with the [[extensor carpi ulnaris]] to produce adduction (also known as ulnar deviation) of the hand at the wrist joint.

#### Mnemonic
To remember the sequence of the superficial muscles of the anterior forearm from lateral to medial, use the phrase:
**"Pretti Found Pamela for Fight"**
*   **P**retti: [[Pronator teres]]
*   **F**ound: Flexor carpi radialis
*   **P**amela: Palmaris longus
*   **F**or: Flexor carpi ulnaris
*   **F**ight: [[Flexor digitorum superficialis]]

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
