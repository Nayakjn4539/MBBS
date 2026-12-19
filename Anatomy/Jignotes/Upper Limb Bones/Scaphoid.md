---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 281
---

# Scaphoid

### Identification and Location
The scaphoid is a boat-shaped miniature bone and is the most lateral bone of the proximal row of the carpal bones in the wrist. It plays a critical role in maintaining the stability and mechanics of the wrist joint and the midcarpal joint.

**Mnemonic to remember the Carpal Bones:**
*“She Looks Too Pretty, Try To Catch Her”*
(Lateral to medial)
*   **Proximal row:** **S**caphoid, **L**unate, **T**riquetral, **P**isiform 
*   **Distal row:** **T**rapezium, **T**rapezoid, **C**apitate, **H**amate 

### Anatomical Features
*   **Shape:** It is boat-shaped (from Greek *skaphos*, meaning boat).
*   **Tubercle of the scaphoid:** A prominent bony projection situated on its lateral side, which is directed laterally, forwards, and downwards.
*   **Surfaces:** 
    *   The dorsal non-articular surface is generally larger than the palmar non-articular surface.
    *   The lateral surface is non-articular. 
    *   It forms the major component of the floor of the anatomical snuffbox.

> [!warning] Diagram Alert
> the anatomical snuffbox showing the scaphoid bone forming its bony floor

### Articulations
The scaphoid articulates with five bones to form multiple complex joints in the hand and wrist. 

| Articulating Bone | Position relative to Scaphoid | Joint Formed |
| :--- | :--- | :--- |
| **[[Radius]]** | Proximal (convex surface of scaphoid fits into the radius) | [[Radiocarpal joint]] (Wrist joint) |
| **[[Lunate]]** | Medial (flat semilunar facet) | Intercarpal joint |
| **[[Capitate]]** | Medial (deeply concave distal surface of scaphoid) | Midcarpal joint |
| **[[Trapezium]]** | Distal (continuous convex surface) | Midcarpal joint |
| **[[Trapezoid]]** | Distal (continuous convex surface) | Midcarpal joint |

### Muscular and Ligamentous Attachments
*   **[[Flexor retinaculum]]**: Attaches laterally to the tubercle of the scaphoid (and the crest of the trapezium) to form the roof of the [[carpal tunnel]].
*   **[[Abductor pollicis brevis]]**: A few fibers take origin from the tubercle of the scaphoid.
*   **Radial collateral ligament**: Attaches to the narrow, rough lateral surface of the bone.

### Blood Supply
Understanding the vascular anatomy of the scaphoid is paramount because of its high vulnerability to ischemic complications.
*   **Normal Pattern:** Typically, the scaphoid receives its blood supply from two primary nutrient arteries—one entering the palmar surface of the tubercle and another entering the dorsal surface of the body.
*   **Variant Pattern (13% of population):** In a subset of individuals, all blood vessels enter *only* through the distal half or the tubercle of the bone. Because the blood flows in a retrograde fashion (from distal to proximal), the proximal pole relies entirely on vessels crossing the waist of the scaphoid.

> [!warning] Diagram Alert
> retrograde blood supply of the scaphoid bone demonstrating vulnerable proximal pole

### Clinical Anatomy
#### Scaphoid Fracture
The scaphoid is the most frequently fractured carpal bone.
*   **Mechanism of Injury:** Usually caused by a fall on the outstretched hand (FOOSH injury) or on the tips of the fingers. The bone typically fractures transversely through its narrowest part, the "waist," at right angles to its long axis.
*   **Clinical Presentation:**
    *   Pain, tenderness, and swelling localized specifically in the anatomical snuffbox.
    *   Severe pain elicited on longitudinal percussion (tapping) of the thumb and index finger.
*   **Complications:**
    *   **[[Avascular necrosis]]**: If the fracture occurs at the surgical waist in a patient with a retrograde blood supply (vessels entering only distally), the blood supply to the proximal fragment is severed. The proximal pole undergoes bone death (avascular necrosis), presenting with chronic pain in the anatomical snuffbox.
    *   **Non-union:** The scaphoid is highly susceptible to delayed union or non-union because a large portion of it is covered by articular cartilage, leaving a limited surface area for arterial inflow. 
    *   **Residual Disability:** Leads to secondary [[osteoarthritis]], with disability being more marked in the midcarpal joint than in the wrist joint.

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
