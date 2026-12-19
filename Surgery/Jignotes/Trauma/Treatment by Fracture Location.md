---
status: pending
tags: []
subject: Surgery
topic: Trauma
up: 51
---
# Treatment by Fracture Location

The management of fractures varies significantly based on the anatomical region of the bone involved: the **diaphysis** (shaft), the **metaphysis** (flared end), or the **epiphysis** (articular surface).

> [!warning] Diagram Alert
> Illustration showing a long bone divided into three zones: Diaphysis (shaft), Metaphysis (neck), and Epiphysis (joint end), with examples of fractures in each zone.

### 1. Diaphyseal Fractures (Shaft Fractures)

Fractures of the diaphysis occur in the central shaft of long bones (e.g., femur, tibia, humerus).

*   **Principles of Treatment:**
    *   **Goal:** The primary objective is to restore **length**, **alignment**, and **rotation**.
    *   **Anatomical Reduction:** Perfect anatomical reduction (making it look exactly like it did before) is generally *not* required for the bone to heal and function well, provided the alignment and length are correct.
    *   **Healing Mechanism:** Treatment strategies often aim for **indirect (secondary) bone healing**, involving the formation of callus.

*   **Methods of Fixation:**
    *   **Intramedullary Nailing:** This is generally the treatment of choice for diaphyseal fractures, particularly in the lower limb (femur and tibia). Nails act as an internal splint, sharing the load with the bone.
    *   **Plate and Screw Fixation:** Can be used for diaphyseal fractures (e.g., humeral shaft, radius, and ulna). Plates are associated with higher union rates in certain contexts but require open surgery.
    *   **Functional Bracing:** Often used for humeral shaft fracture if the radial nerve is intact and alignment is acceptable.

*   **Specific Considerations:**
    *   **Radius and Ulna:** unlike the femur or humerus, diaphyseal fractures of the forearm require **precise reduction** to maintain the functions of pronation and supination.

### 2. Metaphyseal Fractures

Fractures of the metaphysis occur in the cancellous bone between the diaphysis and the articular surface. According to the AO classification, these are often classified as **Type A (Extra-articular)**, **Type B (Partial articular)**, or **Type C (Complete articular)**.

*   **Principles of Treatment:**
    *   **Goal:** In extra-articular types (Type A), the goal is to restore mechanical alignment, length, and rotation.
    *   **Mobilization:** Because these fractures are close to the joint, stable fixation is prioritized to allow for **early joint movement** and rehabilitation to prevent stiffness.
    *   **Healing Mechanism:** These fractures often heal well due to the rich blood supply of cancellous bone, but malunion can affect joint mechanics.

*   **Methods of Fixation:**
    *   **Plate and Screw Fixation:** Commonly used to achieve stable fixation. **Locking plate technology** is particularly useful here; it creates a fixed-angle construct that acts like an internal fixator, which is advantageous in osteoporotic bone.
    *   **[[External Fixation]]:** May be used if soft tissues are compromised or as a temporary measure (damage control).
    *   **Kirschner Wires (K-wires):** Used in smaller joints or paediatric fractures. In distal radius fractures, they may be placed intrafocally (Kapandji technique) to buttress fragments.
    *   **Injectable Bone Substitutes:** May be used to fill bone voids (common in metaphyseal compression fractures) and augment fixation.

*   **Specific Examples:**
    *   **Colles' Fracture**: A common metaphyseal fracture of the distal radius. Can often be treated with closed reduction and cast, or volar locking plates if unstable.

### 3. Intra-Articular Fractures

These fractures extend into the joint surface, disrupting the cartilage and the joint congruity.

*   **Principles of Treatment:**
    *   **Goal:** The gold standard is **anatomical reduction**. The joint surface must be restored perfectly to prevent post-traumatic [[osteoarthritis]].
    *   **Stability:** **Absolute stability** is required to facilitate direct (primary) bone healing and ensure the articular surface remains smooth during movement.
    *   **Movement:** Early mobilization is critical to nourish the articular cartilage and prevent fibrosis/stiffness.

*   **Methods of Fixation:**
    *   **Open Reduction and Internal Fixation (ORIF):** Almost always required.
    *   **Lag Screws:** Used to generate compression across the fracture site to close gaps in the articular surface.
    *   **Buttress Plates:** Used to prevent the sliding or shearing of fracture fragments.
    *   **Arthroplasty (Joint Replacement):** If the comminution (fragmentation) is too severe to reconstruct, or in elderly patients with poor bone stock, primary joint replacement may be performed to restore function immediately.

### Summary of Treatment by Location

| Feature | **Diaphyseal Fracture** | **Metaphyseal Fracture** | **Intra-Articular Fracture** |
| :--- | :--- | :--- | :--- |
| **Location** | Shaft of long bone | End of bone, near joint (extra-articular) | Extends into joint surface |
| **Reduction Goal** | Length, Alignment, Rotation | Alignment, Rotation, Stability | **Anatomical Reduction** (Perfect fit) |
| **Primary Fixation** | Intramedullary Nail | Locking Plate, External Fixator | Lag Screw, Plates, Arthroplasty |
| **Healing Type** | Secondary (Callus) | Secondary or Primary | Primary (Direct) |
| **Major Risk** | Malunion, Non-union | Malunion, Joint Stiffness | Post-traumatic Osteoarthritis |

### Special Considerations

*   **Pathological Fracture:**
    *   Fractures through metastases or abnormal bone.
    *   Healing is unpredictable.
    *   **Diaphysis:** Treated with intramedullary nails.
    *   **Metaphysis/Epiphysis:** Often best treated with **prosthetic replacement** (arthroplasty) because internal fixation may fail in weak bone.
    *   Aim is to improve pain and maintain mobility, not necessarily prolonged rest for healing.

*   **Open Fracture:**
    *   Any fracture communicating with the external environment.
    *   Requires urgent **debridement**, **stabilization** (often external fixation initially), and soft tissue coverage.

---
**Mnemonic for Fracture Management Principles:** **4 R's**
1.  **R**educe (Get it straight)
2.  **R**etain (Hold it there - Fixation/Cast)
3.  **R**ehabilitate (Get it moving)
4.  **R**ecord (Document neurovascular status)
*(Adapted from principles: Reduce, Hold, Heal, Rehabilitate)*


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
