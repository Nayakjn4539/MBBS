---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 312
---

# Deep Fascia of Hand

### Overview of the Deep Fascia of the Hand
The [[deep fascia]] of the hand is highly specialized to form a continuous structural framework that holds tendons in place, protects underlying neurovascular structures, and enhances the mechanical efficiency of the hand's grip. 

It is distinctly modified into three major components:
1. **[[Flexor retinaculum]]** (at the wrist)
2. **[[Palmar aponeurosis]]** (in the hollow of the palm)
3. **Fibrous flexor sheaths** (in the digits)

---

### 1. Flexor Retinaculum
The flexor retinaculum is a strong, thickened fibrous band that bridges the anterior concavity of the carpal bones, converting it into an osseofibrous tunnel known as the [[carpal tunnel]].

*   **Medial Attachments:** Pisiform bone and the hook of hamate.
*   **Lateral Attachments:** Tubercle of the scaphoid bone and crest of the [[trapezium]].

**Mnemonic for Flexor Retinaculum Attachments:**
**P**eople **H**ave **S**trong **T**endons 
*   **P**isiform 
*   **H**ook of hamate 
*   **S**caphoid tubercle 
*   **T**rapezium crest

*   **Clinical Anatomy:** 
    *   **[[Carpal Tunnel Syndrome]] (CTS):** Compression of the [[median nerve]] as it passes deep to the flexor retinaculum through the carpal tunnel. It presents with motor, sensory, vasomotor, and trophic symptoms, including wasting of the thenar eminence (producing an ape-like hand) and tingling/numbness in the lateral 3½ digits.

> [!warning] Diagram Alert
> transverse section of the wrist showing the attachments of the flexor retinaculum and contents of the carpal tunnel

---

### 2. Palmar Aponeurosis
The palmar aponeurosis represents the central, thickened portion of the deep fascia of the palm. It protects the [[superficial palmar arch]], long flexor tendons, and the terminal branches of the median nerve and [[ulnar nerve]].

**Structure and Extent:**
*   **Shape:** Triangular.
*   **Apex (Proximal):** Blends with the distal margin of the flexor retinaculum and is continuous with the tendon of the [[palmaris longus]].
*   **Base (Distal):** Directed distally towards the fingers. It divides into four slips corresponding to the medial four digits (index, middle, ring, and little fingers). 
*   **Extensions:** Each of the four slips further divides into two bands that blend with the fibrous flexor sheaths, the deep transverse metacarpal ligament, and the capsules of the [[metacarpophalangeal joints]].

**Fibre Organization:**
*   *Longitudinal fibres:* Superficial layer, continuing directly from the palmaris longus.
*   *Transverse fibres:* Deepest layer, also known as Skoog fibres.
*   *Vertical fibres:* Also known as the vertical fibres of Grapow, these pass from the dermis between the longitudinal and transverse fibres to firmly anchor the palmar skin and prevent shearing during gripping.

**Clinical Anatomy:**
*   **[[Dupuytren's contracture]]:** An inflammatory, fibrotic thickening and contraction of the palmar aponeurosis, most commonly involving its ulnar side. It pulls the affected digits (usually the ring and little fingers) into fixed flexion at the metacarpophalangeal joints and proximal [[interphalangeal joints]]. The distal phalanges remain unaffected.

---

### 3. Fibrous Flexor Sheaths
The deep fascia on the palmar aspect of the digits is modified into thick, tough tubes called fibrous flexor sheaths.
*   They attach to the margins of the phalanges and the palmar ligaments of the interphalangeal joints.
*   They create blind osseo-aponeurotic tunnels that hold the long flexor tendons (tendons of the [[flexor digitorum superficialis]] and [[flexor digitorum profundus]]) firmly against the bones.
*   **Function:** Prevent the bow-stringing of tendons during active flexion of the digits.

> [!warning] Diagram Alert
> palmar aspect of a digit showing the fibrous flexor sheath and its cruciate and anular pulley arrangements

---

### Fascial Spaces of the Hand
The arrangement of the deep fascia and fascial septa in the hand creates multiple potential surgical spaces. These are highly clinically significant because they can become infected and distended with pus.

#### A. Palmar Spaces
1.  **Pulp space of the fingers:** 
    *   Subcutaneous fat at the fingertips is divided into tight compartments by fibrous septa passing from the skin to the periosteum of the distal phalanx.
    *   *Clinical Anatomy:* Infection here is called a **whitlow**. Rising pressure in this closed space causes severe throbbing pain and can occlude the supplying blood vessels, leading to ischemic necrosis of the distal four-fifths of the distal phalanx.
2.  **[[Midpalmar space]]**
3.  **[[Thenar space]]**

| Feature | Midpalmar Space | Thenar Space |
| :--- | :--- | :--- |
| **Shape** | Triangular | Triangular |
| **Situation** | Under the inner (ulnar) half of the hollow of the palm | Under the outer (radial) half of the hollow of the palm |
| **Proximal Extent** | Distal margin of the flexor retinaculum | Distal margin of the flexor retinaculum |
| **Distal Extent** | Distal palmar crease | Proximal transverse palmar crease |
| **Proximal Communication** | Communicates with the forearm space of Parona | Communicates with the forearm space of Parona |
| **Distal Communication** | Fascial sheaths of the 3rd and 4th lumbrical muscles | Fascial sheath of the 1st lumbrical muscle |
| **Surgical Drainage** | Incision in either the 3rd or 4th web space | Incision in the first web space, posteriorly |

#### B. Dorsal Spaces
1.  **[[Dorsal subcutaneous space]]:** Located immediately deep to the loose skin of the dorsum of the hand.
2.  **[[Dorsal subaponeurotic space]]:** Situated between the metacarpal bones and the extensor tendons (which are united by a thin aponeurosis).

#### C. Forearm Space of Parona
*   A rectangular space located deep in the lower part of the forearm, just above the wrist.
*   Located anterior to the [[pronator quadratus]] and deep to the long flexor tendons.
*   It communicates distally with the midpalmar space. Infections from the ulnar bursa can easily spread proximally into the forearm space of Parona.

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
