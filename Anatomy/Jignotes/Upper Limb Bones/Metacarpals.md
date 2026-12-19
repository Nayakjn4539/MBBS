---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 289
---

# Metacarpals

### General Features of Metacarpals
The metacarpal bones are five miniature long bones that form the skeleton of the palm. They are numbered from the lateral to the medial side, with the first metacarpal relating to the thumb. 

Each metacarpal bone consists of three main parts:
*   **Head (Distal End):** It is rounded, with an articular surface extending more anteroposteriorly than laterally. The articular surface extends further onto the palmar surface. The heads articulate with the proximal phalanges and form the knuckles during flexion.
*   **Shaft (Body):** The shaft is concave on its palmar surface. Its dorsal surface bears a flat, triangular area in its distal portion.
*   **Base (Proximal End):** The base is irregularly expanded and articulates with the distal row of carpal bones and the adjacent metacarpals.

> [!warning] Diagram Alert
> drawing showing the dorsal and palmar views of the five metacarpal bones highlighting the base shaft and head of each

### Differences Between Metacarpals and Metatarsals
| Feature | Metacarpal bones | Metatarsal bones |
| :--- | :--- | :--- |
| **Head and Shaft Shape** | Prismoid in shape | Flattened from side-to-side |
| **Thickness of Shaft** | Uniform thickness throughout | Tapers distally |
| **Dorsal Surface of Shaft** | Has an elongated, flat triangular area | Uniformly convex |
| **Base** | Irregularly expanded | Appears to be cut sharply and obliquely |

### Characteristics and Side Determination of Individual Metacarpals

#### First Metacarpal
*   **Characteristics:** It is the shortest and stoutest of all metacarpal bones. The base has a saddle-shaped articular surface that articulates with the [[trapezium]]. It does not articulate with any other metacarpal bone. It is situated at an angle to the other bones, being rotated medially through 90 degrees, which uniquely permits opposition of the thumb.
*   **Side Determination:** The anterolateral surface of the shaft is larger than the anteromedial surface.

#### Second Metacarpal
*   **Characteristics:** The base is grooved from before backwards.
*   **Side Determination:** The medial edge of the groove on the base is deeper and larger than the lateral edge. The medial side of the base bears an articular strip that is constricted in the middle.

#### Third Metacarpal
*   **Characteristics:** It is the longest metacarpal. The axis of abduction and adduction of the digits passes precisely through its center. The base has a characteristic styloid process projecting superiorly from its dorsolateral corner.
*   **Side Determination:** The styloid process is positioned dorsolaterally. The lateral side of the base has an articular strip constricted in the middle, while the medial side features two small oval facets for articulation with the fourth metacarpal.

#### Fourth Metacarpal
*   **Characteristics:** The base has two small oval facets on its lateral side (for the third metacarpal) and a single elongated facet on its medial side (for the fifth metacarpal).
*   **Side Determination:** The lateral side of the base has two small oval facets; the medial side has an elongated articular strip.

#### Fifth Metacarpal
*   **Characteristics:** The base features an elongated articular strip on its lateral side (for the fourth metacarpal). The medial side of the base is non-articular and bears a prominent tubercle.
*   **Side Determination:** The elongated articular strip is positioned laterally, and the non-articular tubercle is positioned medially.

### Muscle Attachments
The shafts of the metacarpals primarily provide attachment for the palmar interossei and dorsal interossei muscles.
*   **Palmar interossei:** Arise from one bone each (except the third metacarpal, which does not give origin to any palmar interosseous muscle).
*   **Dorsal interossei:** Arise from the adjacent sides of two metacarpal bones.

*Specific Attachments on the First Metacarpal:*
*   The [[opponens pollicis]] inserts onto the radial border (anterolateral surface) of the shaft.
*   The [[abductor pollicis longus]] inserts onto the lateral side of its base.
*   The first palmar interosseous muscle arises from the ulnar side of its base.

### Ossification
*   **Primary Center:** Appears in the shaft during the 9th week of intrauterine life (IUL).
*   **Secondary Center:** Appears during the 2nd to 3rd year of life and fuses with the shaft at about 16-18 years.
*   *Crucial Exception:* The secondary center for the head appears in the 2nd through 5th metacarpals. However, in the 1st metacarpal, the secondary center appears at the **base**.

*Mnemonic for Metacarpal Epiphyses:* **"Big thumb gets the Base, while the rest use their Heads."** (The secondary ossification center for the 1st metacarpal is at its Base, while for the 2nd-5th metacarpals, it is at their Heads).

### Clinical Anatomy
*   **Bennett's fracture:** This is a specific intra-articular fracture of the base of the first metacarpal. It involves the anterior part of the base and is caused by an axial force along its long axis. Clinically, the thumb is forced into a semiflexed position, cannot be opposed, and the patient cannot clench their fist.
*   **Traumatic Fractures:** The other metacarpals may be fractured by direct or indirect violence. Direct violence generally displaces the fractured segment forwards, whereas indirect violence displaces it backwards.
*   **Infections in Children vs. Adults:** Tubercular disease or syphilitic disease of the metacarpals in a child typically localizes in the middle of the diaphysis. This is because the nutrient artery breaks up into a plexus immediately upon reaching the medullary cavity. In adults, the chance of this specific localization is minimized as the nutrient artery is replaced by periosteal vessels as the major blood supply.
*   **Polydactyly:** Occasionally, the first metacarpal may have two epiphyses (one at each end) and bifurcate distally. This can result in an extra digit, meaning the hand will possess six digits.

> [!warning] Diagram Alert
> radiograph or illustration showing a bennetts fracture at the base of the first metacarpal bone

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
