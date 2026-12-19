---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Bone
up: 799
---

# Phalanges 1

### General Overview
The phalanges are the long bones that form the skeleton of the toes, making up the distal portion of the forefoot. There are a total of 14 phalanges in each foot. 

*   **Great toe (hallux):** Contains two phalanges (proximal and distal).
*   **Lateral four toes (lesser toes):** Each contains three phalanges (proximal, middle, and distal).

> [!warning] Diagram Alert
> schematic drawing showing the dorsal and plantar views of the foot highlighting the 14 phalanges, their parts, and corresponding muscle attachments

### Morphological Features
Each phalanx is a miniature long bone that consists of three distinct parts:
1.  **Base (Proximal end):** The expanded, concave proximal portion that articulates with the bone behind it.
2.  **Shaft (Body):** The slender, central portion of the bone.
3.  **Head (Distal end):** The rounded, convex distal portion that articulates with the phalanx ahead of it.

### Articulations
*   **Metatarsophalangeal (MP) joints:** Formed by the articulation between the heads of the [[metatarsals]] and the bases of the proximal phalanges.
*   **[[Interphalangeal joints]] (IP):** Formed between the phalanges themselves. These are hinge-variety synovial joints that permit flexion and extension. 
    *   *Proximal Interphalangeal (PIP) joints:* Between the proximal and middle phalanges.
    *   *Distal Interphalangeal (DIP) joints:* Between the middle and distal phalanges.

### Muscular Attachments
The phalanges act as major insertion sites for both the extrinsic and intrinsic muscles of the foot. 

| Muscle | Site of Insertion | Function at Phalanges |
| :--- | :--- | :--- |
| **Flexor hallucis longus** | Plantar surface of the base of the distal phalanx of the great toe. | Flexes the great toe. |
| **Flexor digitorum longus** | Plantar surfaces of the bases of the distal phalanges of the lateral four toes. | Flexes the lateral four toes. |
| **Extensor hallucis longus** | Dorsal surface of the base of the distal phalanx of the great toe. | Extends the great toe. |
| **Extensor digitorum longus** | Bases of the middle and distal phalanges of the lateral four toes (via dorsal digital expansions). | Extends the lateral four toes. |
| **Flexor digitorum brevis** | Sides of the middle phalanges of the lateral four toes. | Flexes the lateral four toes at PIP joints. |
| **Abductor hallucis** | Medial side of the base of the proximal phalanx of the great toe. | Abducts and flexes the great toe. |
| **Flexor hallucis brevis** | Medial and lateral sides of the base of the proximal phalanx of the great toe. | Flexes the proximal phalanx of the great toe. |
| **Adductor hallucis** | Lateral side of the base of the proximal phalanx of the great toe. | Adducts and flexes the great toe. |
| **Abductor digiti minimi** | Lateral side of the base of the proximal phalanx of the little toe. | Abducts and flexes the little toe. |
| **Flexor digiti minimi brevis**| Lateral side of the base of the proximal phalanx of the little toe. | Flexes the little toe. |
| **Lumbricals / Interossei** | Extensor hoods and bases of the proximal phalanges of the lateral four toes. | Flex the MP joints and extend the IP joints. |

> **Mnemonic to remember the long vs. brevis flexor insertions on the lateral four toes:**
> *“**L**ongus goes **L**onger, **B**revis stays **B**rief.”*
> (Flexor digitorum **longus** travels *longer* to the distal phalanges, while flexor digitorum **brevis** stops *briefly* at the middle phalanges).

### Vascular Supply
The proximal phalanges receive the majority of their arterial blood supply from the **dorsal digital arteries**. 

### Ossification
The phalanges undergo typical long bone ossification but at specific timelines:
*   **Primary centers:** A single primary center appears for the shaft of each phalanx during the *10th week* of fetal life.
*   **Secondary centers (Epiphyses):** A single secondary center appears at the *base* of each phalanx:
    *   *Proximal phalanges:* Appear in the 2nd year of life.
    *   *Middle phalanges:* Appear in the 3rd year of life.
    *   *Distal phalanges:* Appear in the 6th year of life.
*   **Fusion:** All secondary centers fuse with their respective shafts by the *18th year* of life. (The great toe's two phalanges follow a similar pattern, with secondary centers appearing in the 2nd and 3rd years and fusing by the 18th year).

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
