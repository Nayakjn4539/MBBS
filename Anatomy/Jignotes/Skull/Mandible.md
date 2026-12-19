---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1040
---
# Mandible

### Mandible (Lower Jaw)

The mandible is the largest and strongest bone of the face, forming the lower jaw. It houses the lower teeth and articulates with the temporal bone to form the temporomandibular joint. Embryologically, the mandible develops from the first pharyngeal arch. 

---

### Parts of the Mandible
The bone is broadly divided into a horseshoe-shaped **Body** and a pair of vertical **Rami**. 

#### 1. Body of the Mandible
The body contains an outer surface, an inner surface, and two borders (upper and lower).

**Outer Surface:**
*   **Symphysis menti:** The faint median ridge indicating the line of fusion of the two halves of the fetal mandible.
*   **Mental protuberance:** A triangular bony projection at the lower end of the midline (forms the chin). The inferolateral angles form the **mental tubercles**.
*   **Mental foramen:** Located below the interval between the two premolar teeth. It transmits the mental nerve and vessels.
*   **Oblique line:** A continuation of the sharp anterior border of the ramus, running downwards and forwards towards the mental tubercle. 

**Inner Surface:**
*   **Mylohyoid line:** An oblique ridge running downwards and forwards that divides the inner surface into two fossae.
*   **Sublingual fossa:** Located *above* the anterior part of the mylohyoid line; it lodges the sublingual salivary gland.
*   **Submandibular fossa:** Located *below* the posterior part of the mylohyoid line; it lodges the submandibular salivary gland.
*   **Mental spines (Genial tubercles):** Four small projections (two superior and two inferior) located near the midline on the posterior surface of the symphysis menti.

**Borders:**
*   **Upper (Alveolar) Border:** Bears sockets for the lower teeth.
*   **Lower Border (Base):** Thick and rounded. Near the midline, it presents a shallow depression called the **digastric fossa**.

#### 2. Ramus of the Mandible
The ramus is a quadrilateral vertical plate of bone projecting upwards from the posterior part of the body. 

**Surfaces and Borders:**
*   **Lateral Surface:** Flat and rough, providing a large area for muscle attachment.
*   **Medial Surface:** Presents the **mandibular foramen** (transmitting the Inferior alveolar nerve and vessels). The anterior margin of this foramen is guarded by a sharp tongue-like bony projection called the **lingula**. The **mylohyoid groove** runs downwards and forwards from the foramen.
*   **Upper Border:** Features two distinct processes separated by the **mandibular notch**:
    1.  **Coronoid Process (Anterior):** A flattened, triangular projection. 
    2.  **Condylar Process (Posterior):** Consists of an expanded articular **head** (which articulates with the mandibular fossa of the temporal bone) and a constricted **neck**. The anterior surface of the neck presents a depression called the **pterygoid fovea**.

> [!warning] Diagram Alert
> Lateral and medial views of the mandible highlighting major bony landmarks, foramina, and muscle attachment sites

---

### Muscle Attachments

| Muscle | Site of Attachment | Action / Note |
| :--- | :--- | :--- |
| **Masseter** | Lateral surface of the ramus | Elevates the mandible (closes mouth) |
| **Temporalis** | Coronoid process (apex and medial surface) | Elevates and retracts the mandible |
| **Lateral Pterygoid** | Pterygoid fovea (anterior neck of condyle) | Depresses (opens mouth) & protrudes mandible |
| **Medial Pterygoid** | Medial surface of the ramus (near the angle) | Elevates and protrudes the mandible |
| **Mylohyoid** | Mylohyoid line (inner surface of the body) | Forms the floor of the mouth |
| **Genioglossus** | Superior mental spines (genial tubercles) | Protrudes the tongue |
| **Geniohyoid** | Inferior mental spines | Elevates hyoid bone |
| **Anterior Belly of Digastric** | Digastric fossa (base of the mandible) | Depresses the mandible |
| **Buccinator** | Outer alveolar margins (molar region) | Compresses the cheek |

> **Mnemonic for Muscles of Mastication attached to the Mandible:**
> **M**andible **T**akes **M**any **L**oads
> **M**asseter, **T**emporalis, **M**edial pterygoid, **L**ateral pterygoid. 

---

### Age Changes in the Mandible

The mandible undergoes significant morphological changes throughout life, particularly regarding the mandibular angle and the position of the mental foramen.

1.  **Infants and Children:**
    *   The two halves fuse at the symphysis menti during the 2nd year of life.
    *   The mental foramen is located near the *lower* border.
    *   The angle of the mandible is **obtuse (approx. 140°)**.
2.  **Adults:**
    *   The mental foramen is situated midway between the upper and lower borders.
    *   The angle becomes more upright, reducing to **approx. 110° to 120°**.
3.  **Old Age:**
    *   Due to the loss of teeth, the alveolar process is absorbed.
    *   The mental foramen comes to lie closer to the *upper* border.
    *   The angle reverts to being **obtuse (approx. 140°)**.

---

### Sex Differences
*   **Male:** The bone is heavier, thicker, and exhibits stronger muscle markings. The angle of the mandible is prominently **everted** (flared outwards).
*   **Female:** The bone is generally lighter and smoother. The angle of the mandible is **inverted** (turned inwards).

---

### Clinical Anatomy

*   **Fractures of the Mandible:** The mandible typically fractures at its weakest points, which act as stress-relief zones. The three most common sites for mandibular fractures are:
    1.  The neck of the mandible (condylar process).
    2.  The angle of the mandible.
    3.  The canine fossa region (due to the long root of the canine tooth weakening the bone).
*   **Dislocation of the Mandible:** During excessive mouth opening (like a wide yawn), the head of the mandible can slip anteriorly out of the mandibular fossa and into the infratemporal fossa over the articular tubercle. This results in the inability to close the mouth. Reduction is achieved by depressing the jaw downwards and pushing it backwards.
*   **Nerve Vulnerability:** The inferior alveolar nerve runs through the mandibular canal and is highly vulnerable to damage during the extraction of the lower third molar (wisdom tooth).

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
