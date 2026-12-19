---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 313
---

# Palmar Aponeurosis

### Definition and Overview
The Palmar Aponeurosis represents the highly specialized central portion of the [[deep fascia]] of the palm. It is a strong, three-dimensional ligamentous complex designed to protect the underlying neurovascular structures, provide a firm attachment for the overlying skin, and resist immense shearing forces during gripping tasks. 

> [!warning] Diagram Alert
> triangular palmar aponeurosis showing its proximal apex continuous with the palmaris longus tendon and its distal base dividing into four slips targeting the medial four digits

### Shape, Borders, and Attachments
The Palmar Aponeurosis is distinctly triangular in shape and features the following anatomical borders and connections:
*   **Apex (Proximal):** Blends continuously with the distal border of the [[flexor retinaculum]] and serves as the insertion point for the tendon of the [[palmaris longus]] muscle (when present).
*   **Base (Distal):** Directed distally and divides into four distinct slips opposite the heads of the [[metacarpals]] of the medial four digits (index, middle, ring, and little fingers). A much less well-defined fascial bundle passes to the thumb.
*   **Lateral and Medial Margins:** Give rise to the lateral and medial palmar septa, which pass deeply to divide the palm into distinctive fascial compartments.

### Structural Organization: The Fascial Fiber Systems
The structural architecture of the Palmar Aponeurosis consists of longitudinal, transverse, and vertical fiber systems that act together to channel structures and transmit mechanical loads.

#### 1. Longitudinal Fibers
The longitudinal fibers fan out from the apex across the central third of the palm. At the level of the distal slips, they separate into three distinct depth layers:

| Fiber Layer | Anatomical Course and Insertion | Functional Significance |
| :--- | :--- | :--- |
| **Layer 1 (Superficial)** | Inserts directly into the [[dermis]] of the distal palm between the distal palmar crease and the proximal digital crease. | Acts as a horizontal anchorage system to resist shearing forces and prevent skin degloving. |
| **Layer 2 (Intermediate)** | Passes deep to the natatory ligament and neurovascular bundles to fuse with Cleland's ligaments and the lateral digital sheet on either side of the digits. | Tethers the skin of the proximal and middle digital segments. |
| **Layer 3 (Deep)** | Perforates the deep transverse metacarpal ligament to wrap around the [[metacarpophalangeal joints]], attaching to the metacarpal, proximal phalanx, and extensor tendon. | Provides deep structural tethering for joint stability. |

#### 2. Transverse Fibers (Skoog Fibers)
The transverse fibers form the deepest layer of the palmar fascia. They lie proximal to the distal palmar crease and interconnect the anterior fibers of the flexor tendon sheaths with the deep fascia overlying the thenar and hypothenar muscles. Unlike longitudinal fibers, the transverse metacarpal fibers are rarely involved in pathological contractures and act as a reliable surgical landmark protecting the underlying neurovascular bundle. 

#### 3. Vertical Fibers (Septa)
Vertical septa project deeply from the longitudinal bands to compartmentalize the palm into eight narrow channels: four containing the digital flexor tendons and four transmitting the [[lumbricals]] and neurovascular bundles. 

### Anatomical Relations
The Palmar Aponeurosis forms a protective fibrous shield over several critical structures traversing the central palm.
*   **Superficial to:** The [[superficial palmar arch]], the long flexor tendons of the digits, the terminal divisions of the [[median nerve]], and the superficial branch of the [[ulnar nerve]].
*   **Intervals between distal slips:** Allow the passage of the digital vessels, digital nerves, and the tendons of the lumbricals to emerge into the digits.

*Mnemonic to remember what emerges between the four distal slips of the palmar aponeurosis:*
**V**ery **N**ice **L**umbricals
*   **V**essels (digital vessels)
*   **N**erves (digital nerves)
*   **L**umbricals (tendons of the lumbricals)

### Clinical Anatomy: [[Dupuytren's Contracture]]
Dupuytren's Contracture (or Dupuytren's disease) is a fibroproliferative disorder involving the progressive thickening and shortening of the Palmar Aponeurosis, most commonly on its ulnar aspect. 

*   **Pathogenesis:** The normal physiological "bands" of the palmar fascia are pathologically replaced by thickened collagenous "cords". This is driven by excessive myofibroblast activity, aligning along lines of mechanical traction. The superficial pretendinous bands (Layer 1) are most frequently involved.
*   **Clinical Presentation:** Patients present with palpable nodules that eventually tether the skin to the deep fascia, causing characteristic skin pits. Contracture of the pretendinous cords leads to fixed flexion deformities at the metacarpophalangeal joints and proximal interphalangeal joints.
*   **Affected Digits:** The ring finger is most commonly affected, followed by the little finger. The terminal phalanx typically remains unaffected as the pathological cords do not usually extend to the distal interphalangeal joint.
*   **Treatment:** Interventions include radiotherapy (to suppress myofibroblast turnover), percutaneous needle fasciotomy, enzymatic disruption using collagenase, or surgical removal of the diseased cord (fasciectomy) and overlying skin (dermofasciectomy).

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
