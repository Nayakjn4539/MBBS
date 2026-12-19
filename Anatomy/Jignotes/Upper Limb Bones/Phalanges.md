---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 291
---

# Phalanges

### Phalanges of the Upper Limb

**Overview of Phalanges**
* There are **14 phalanges** in each hand.
* The thumb (pollex) contains two phalanges: a proximal phalanx and a distal phalanx.
* The remaining four fingers (index, middle, ring, and little) each contain three phalanges: proximal phalanx, middle phalanx, and distal phalanx.

> [!warning] Diagram Alert
> Bones of the hand highlighting the proximal, middle, and distal phalanges

**General Features of a Phalanx**
Each phalanx is a miniature [[long bone]] consisting of three distinct parts:
* **Base (proximal end):** Expanded to articulate with the bone proximal to it.
* **Shaft (body):** Tapers distally and is concave on its palmar surface. 
* **Head (distal end):**
  * In the proximal and middle phalanges, the head presents a pulley-shaped articular surface.
  * In the distal phalanges, the head is non-articular. Instead, it is marked anteriorly by a rough, horseshoe-shaped tuberosity that supports the sensitive pulp of the finger (fingertip).

**[[Joints]] Formed by Phalanges**
| Joint Name | Bones Involved | Joint Type |
| :--- | :--- | :--- |
| **[[Metacarpophalangeal joints]] (MCP)** | Heads of metacarpal bones and bases of proximal phalanges | Condylar/Ellipsoid synovial joint |
| **Proximal interphalangeal joints (PIP)** | Head of proximal phalanx and base of middle phalanx | Hinge synovial joint |
| **Distal interphalangeal joints (DIP)** | Head of middle phalanx and base of distal phalanx | Hinge synovial joint |

**Major Muscle Attachments**
* **Distal Phalanx:**
  * *Palmar surface of the base:* Receives the insertion of the flexor digitorum profundus tendon. (In the thumb, this receives the flexor pollicis longus tendon).
  * *Dorsal surface of the base:* Receives the terminal slips of the extensor expansion (dorsal digital expansion).
* **Middle Phalanx:**
  * *Sides of the shaft:* Receive the bifurcated slips of the flexor digitorum superficialis tendon.
  * *Dorsal surface of the base:* Receives the central slip of the extensor expansion.
* **Proximal Phalanx:**
  * *Base (medial and lateral sides):* Provide attachment sites for the [[lumbricals]] and interossei muscles.

**Ossification of Phalanges**
* **Primary Center:** A single primary center appears for the diaphysis (shaft) during the 10th week of fetal life.
* **Secondary Center:** A single secondary center (epiphysis) appears exclusively at the **base** of the phalanx (appearing in the 2nd to 6th years and fusing by the 18th year). 
  * *Note:* This distinguishes them from typical long bones, which have secondary centers at both ends.

**Clinical Anatomy**
* **Phalangeal Fractures:** The fracture of the distal phalanx of the middle finger is the most common. It is typically managed by strapping the injured finger to an adjacent normal finger, a simple but highly effective technique known as a **buddy splint**.
* **Bone Infections in Children:** Tubercular disease or syphilitic disease of the phalanges in a child localizes directly in the middle of the diaphysis (rather than the metaphysis). This occurs because the nutrient artery breaks up into a dense plexus immediately upon reaching the medullary cavity. In adults, the blood supply shifts primarily to periosteal vessels, reducing this specific risk.
* **Polydactyly:** A congenital anomaly characterized by the presence of extra digits. In some anatomical variants, the thumb may possess three phalanges instead of two, often associated with a bifurcated first metacarpal.

**Mnemonics**
To remember the sequence of bone structures from the wrist to the fingertips:
* **C**razy **M**onkeys **P**lay
  * **C**arpals
  * **M**etacarpals
  * **P**halanges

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
