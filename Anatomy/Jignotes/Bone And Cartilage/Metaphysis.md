---
status: pending
tags: []
subject: Anatomy
topic: Bone And Cartilage
up: 15
---

# Metaphysis

### Definition and Anatomical Features

The metaphysis is the terminal portion of the diaphysis (shaft) that directly adjoins the epiphyseal plate (growth plate) in a developing long bone.

- **Active Bone Formation:** It is the epiphyseal end of the diaphysis and serves as the zone of active growth and [[bone formation]].
- **Vascularity:** The metaphysis is a highly vascular region.
- **Structural Composition:** Unlike the central diaphysis, the metaphysis does not contain a true marrow cavity.
- **Musculoskeletal Anchor:** Numerous muscles and ligaments commonly attach to the bone at this region.
- **Mineral Storage:** Even after lengthwise bone growth has ceased and the epiphyseal plate has fused, the calcium-turnover function remains most active here, allowing the metaphysis to act as a vital storehouse of calcium.

> [!warning] Diagram Alert
> schematic representation of a growing long bone showing the distinct zones of the diaphysis metaphysis epiphyseal plate and epiphysis along with their respective blood supplies

### Blood Supply

The rich vascular network of the metaphysis undergoes significant changes depending on the developmental stage of the bone:

1.  **Before Epiphyseal Fusion:**
    - The metaphysis receives its blood supply via terminal branches of the nutrient artery and metaphyseal arteries derived from neighboring systemic vessels.
    - The vessels here form distinct end arteries that loop back on themselves, creating characteristic **"hair-pin" bends** near the epiphyseal plate.
2.  **After Epiphyseal Fusion:**
    - Once the growth plate ossifies, extensive vascular communications are established between the metaphyseal arteries and epiphyseal arteries.
    - The vulnerable end-arteries disappear, changing the physiological and clinical characteristics of the region.

> **Mnemonic for Metaphysis Features:**
> Remember **"VASC"**
> **V** - **V**ascular region (hair-pin bends)
> **A** - **A**ctive bone growth site
> **S** - **S**torehouse of calcium
> **C** - **C**ommon site for osteomyelitis

### Clinical Anatomy and Pathologies

#### 1. Osteomyelitis in Children

The metaphysis is the most common site of osteomyelitis (bone infection) in children.

- **Mechanism:** Bacteria or emboli traveling in the bloodstream are easily trapped within the sluggish flow of the "hair-pin" bends of the metaphyseal end arteries.
- **Consequence:** The trapped bacteria cause local [[infarction]] and subsequent infection. Once epiphyseal fusion occurs in adulthood and the end-arteries anastomose, the metaphysis is no longer as uniquely susceptible to osteomyelitis.

#### 2. Joint Space Involvement (Septic Arthritis)

In certain locations, the capsular attachment of a joint extends beyond the epiphysis to enclose the metaphysis.

- If the metaphysis is located intracapsularly (completely or partly inside the joint capsule), a metaphyseal infection can rapidly breach the bone cortex and spread into the joint cavity, resulting in [[septic arthritis]].
- Conversely, primary joint disease can easily spread to affect the underlying actively growing metaphysis.

#### 3. Developmental Anomalies

- **Multiple Exostoses (Diaphyseal Aclasis):** Interference with the remodeling process can cause abnormal bony masses to form in the metaphyseal region. These masses often protrude outward from the bone, forming a benign exostosis.
- **Dyschondroplasia (Enchondromatosis):** Excessive, disorderly proliferation of cartilage cells in the epiphyseal plate or a failure of the cartilage to be replaced by bone can leave irregular, tumor-like masses of cartilage isolated within the metaphysis.

> [!warning] Diagram Alert
> clinical illustration showing the spread of metaphyseal infection into an adjacent joint cavity versus an extracapsular metaphysis where the infection remains confined to the bone

### Relationship of Metaphysis to Joint Capsules

The extent to which the metaphysis is enclosed by the joint capsule dictates its susceptibility to spreading joint infections.

| **Bone Region**          | **Relation to Joint Capsule**                                 |
| :----------------------- | :------------------------------------------------------------ |
| **Upper End of Humerus** | Partly intracapsular                                          |
| **Lower End of Humerus** | Partly intracapsular                                          |
| **Upper End of Radius**  | Intracapsular                                                 |
| **Lower End of Radius**  | Completely extracapsular                                      |
| **Upper End of Ulna**    | Metaphysis and part of diaphysis related to capsular line |
| **Lower End of Ulna**    | Partly intracapsular                                          |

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
