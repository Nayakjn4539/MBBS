---
status: pending
tags: []
subject: Anatomy
topic: Bone And Cartilage
up: 11
---

# Periosteum

### Gross Anatomy and Overview
The periosteum is a thick, condensed, and highly vascular fibrous membrane that covers the external surface of bones. It acts as a crucial interface between the bone and surrounding soft tissues, providing structural support, nutrition, and a reservoir of cells for bone growth and repair.

**Exceptions to Periosteal Covering:**
The periosteum completely surrounds the [[compact bone]] of the diaphysis but is inherently **absent** at the following specific sites:
*   **Articular surfaces:** Areas covered by [[hyaline cartilage]] within synovial joints.
*   **Entheses:** Specific points of direct insertion for tendons and ligaments.
*   **Sesamoid bones:** Such as the [[patella]], which develop within tendons.
*   **Intracapsular bone regions:** Such as the neck of the femur inside the joint capsule.

> [!warning] Diagram Alert
> A cross-section of a long bone showing the outer periosteum, inner endosteum, compact bone, and the medullary cavity

### Histological Structure
Histologically, the periosteum is composed of two distinct layers: an outer fibrous layer and an inner cellular layer. 

| Layer | Composition | Key Features |
| :--- | :--- | :--- |
| **Outer Fibrous Layer** | Dense irregular [[connective tissue]], primarily type I collagen fibers, and fibroblasts. | Highly vascular and richly innervated. Protects the bone and provides secure attachments for muscles and associated fascial planes. |
| **Inner Cellular Layer** (Osteogenic Layer) | Osteoprogenitor cells, [[osteoblasts]], and bone-lining cells. | Highly active during fetal development and childhood for bone growth. In adults, it is resting but reactivates during [[fracture healing]]. |

### Structural Connections
*   **Sharpey's fibers (Perforating Fibers):** Thick bundles of collagen fibers that run obliquely or at right angles from the periosteum to penetrate deep into the outer cortical bone. They firmly tether the periosteum to the underlying bone tissue.
*   **Joint Capsules:** At the articular margins of bones, the fibrous layer of the periosteum becomes completely continuous with the fibrous capsule of the corresponding joint.

### Vascular and Nerve Supply
*   **Arterial Supply:** The periosteum possesses a rich network of periosteal arteries derived from neighboring muscular plexuses. These vessels ramify beneath the membrane and send branches through Volkmann's canals to nourish the outer one-third of the compact bone cortex.
*   **Innervation:** The periosteum has a profoundly rich sensory nerve supply, making it the most pain-sensitive part of the bone. It is acutely sensitive to tearing, tension, and changes in pressure. 

### Functions of the Periosteum
*   **Appositional Growth:** The inner osteogenic layer allows the bone to grow in thickness (girth) by generating new osteoblasts that deposit bone matrix on the existing surface.
*   **Bone Repair:** In the event of a fracture, osteoprogenitor cells rapidly proliferate and differentiate to form a callus, mediating the process of fracture healing.
*   **Nutrition:** Acts as a conduit for [[blood vessels]] supplying the outer cortex.
*   **Mechanical Anchoring:** Provides a sturdy attachment site for [[skeletal muscle]] tendons and ligaments.

> **Mnemonic:** To remember the core roles of the periosteum, think **PRO**:
> **P**rotection & Pain (richly innervated)
> **R**epair (fracture callus formation)
> **O**steogenesis (appositional growth)

### Clinical Anatomy and Applied Aspects
*   **Periosteal Pain:** Because the periosteum is highly innervated, pathologies that stretch or tear it—such as bone fractures, osteomyelitis, or expanding bone tumors (e.g., [[osteosarcoma]])—cause severe, acute pain. Conversely, drilling directly into compact bone without anesthesia causes only mild, aching discomfort if the periosteum has been bypassed or locally anesthetized.
*   **Subperiosteal Hematoma:** Trauma or certain nutritional deficiencies (like Vitamin C deficiency leading to [[scurvy]]) can cause bleeding between the periosteum and the underlying bone. The tightly adherent Sharpey's fibers usually limit the spread of the hematoma, confining it to the boundaries of the affected bone.
*   **Delayed Fracture Healing:** In locations where the periosteum is naturally absent, such as the intracapsular neck of the [[femur]], fractures are notoriously slow to heal or may succumb to non-union or [[avascular necrosis]].
*   **Patellectomy:** The patella completely lacks a periosteum. Therefore, if it sustains a severe comminuted fracture, it has negligible capacity for regeneration. Total removal of the bone (patellectomy) is often the treatment of choice, as it does not severely impair knee movement.
*   **Bone Grafting:** When harvesting bone grafts (e.g., from the [[fibula]] or [[tibia]]), maintaining an intact periosteum on the graft significantly improves its viability and integration at the recipient site due to the preserved osteogenic potential.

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
