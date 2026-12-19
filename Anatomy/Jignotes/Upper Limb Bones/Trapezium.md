---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 285
---

# Trapezium

### Anatomical Location and General Features
The trapezium is a small, irregularly shaped carpal bone located in the distal row of the wrist. It is the most lateral bone of the distal row, situated directly proximal to the thumb. The name is derived from Greek, meaning a "four-sided geometric figure". 

*   **Palmar (Anterior) Surface:** This surface features a prominent vertical groove that transmits the tendon of the [[flexor carpi radialis]]. The groove is limited laterally by a prominent bony ridge known as the crest of the trapezium or tubercle of the trapezium.
*   **Distal Surface:** It bears a characteristic sellar (concavoconvex or saddle-shaped) articular surface that interfaces with the base of the first metacarpal bone.
*   **Dorsal Surface:** The dorsal aspect is rough, slightly grooved, and narrower than the palmar surface.
*   **Lateral Surface:** This surface is narrow and rough, providing a strong attachment site for the radial collateral ligament.

> [!warning] Diagram Alert
> Palmar and dorsal views of the trapezium bone highlighting its crest, the groove for the flexor carpi radialis, and its articular facets

### Articulations
The trapezium articulates with four bones within the hand and wrist complex. 

| Articulating Bone | Position Relative to Trapezium |
| :--- | :--- |
| **[[Scaphoid]]** | Proximal |
| **First metacarpal bone** | Distal |
| **Second metacarpal bone** | Distomedial |
| **[[Trapezoid]]** | Medial |

> [!warning] Diagram Alert
> Articulations of the trapezium within the carpal architecture, showing its relationship with the scaphoid, trapezoid, and the first and second metacarpal bones

### Muscle and Ligament Attachments
The trapezium serves as a critical anchor point for the ligaments that form the [[carpal tunnel]] and the muscles responsible for the movement of the thumb.

| Structure | Type | Attachment Site on Trapezium |
| :--- | :--- | :--- |
| **[[Flexor retinaculum]]** | Ligament | Crest of the trapezium (Tubercle) |
| **Radial collateral ligament** | Ligament | Lateral surface |
| **[[Abductor pollicis brevis]]** | Muscle (Origin) | Tubercle/Crest and the flexor retinaculum |
| **[[Flexor pollicis brevis]]** (Superficial head) | Muscle (Origin) | Crest of the trapezium and the flexor retinaculum |
| **[[Opponens pollicis]]** | Muscle (Origin) | Crest of the trapezium and the flexor retinaculum |

### Associated Joints
*   **[[First carpometacarpal joint]]:** Formed by the articulation between the distal sellar surface of the trapezium and the base of the first metacarpal bone. 
*   **Joint Type:** It is a unique saddle-variety synovial joint.
*   **Movements:** This joint is highly versatile, permitting flexion, extension, abduction, adduction, and most importantly, opposition of the thumb. Opposition allows the hand to grasp and hold objects efficiently.

### Clinical Anatomy
*   **Degenerative Joint Disease (Osteoarthritis):** The first carpometacarpal joint bears significant mechanical stress during gripping and pinching. As a result, it frequently undergoes degenerative changes with advancing age, presenting as a highly painful condition at the base of the thumb.

### Mnemonic for Carpal Bones
To remember the arrangement of the carpal bones from lateral to medial (proximal row first, followed by the distal row):
**"She Looks Too Pretty, Try To Catch Her"**
*   **Proximal row:** **S**caphoid, **L**unate, **T**riquetral, **P**isiform.
*   **Distal row:** **T**rapezium, **T**rapezoid, **C**apitate, **H**amate. *(Note: **Tr**y comes before **T**o; **Tr**apezium is lateral to the **T**rapezoid)*.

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
