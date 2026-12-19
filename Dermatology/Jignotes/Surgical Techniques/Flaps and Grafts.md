---
status: pending
tags: []
subject: Dermatology
topic: Surgical Techniques
up: 321
---

# Flaps and Grafts

### Surgical Techniques: Flaps and Grafts

#### Healing by Second Intention
Before discussing flaps and grafts, it is important to consider healing by second intention, which yields excellent results in select clinical settings without the need for complex closures.
*   **Indications:** 
    *   Superficial wounds in concave areas (e.g., medial canthus, conchal bowl, junction between nose and cheek).
    *   Partial-thickness wounds involving the mucosa of the lip.
    *   Elderly or frail patients with decreased cosmetic concerns where minimal surgical intervention is preferred.
*   **Complications/Disadvantages:** 
    *   Because contraction occurs during wound healing, wounds adjacent to a free margin may result in a pull and distortion (e.g., pull on a nasal rim or eyelid).
    *   Wounds may heal with hypertrophic or pigmentary changes.

---

#### Skin Flaps
**Definition:** Local skin flaps are geometric segments of tissue contiguous with a skin defect that are advanced, rotated, or transposed to close a wound. 
*   **Advantage:** Flaps provide better approximation of skin texture and color, hide incision lines, redirect tension vectors, and effectively cover exposed cartilage and bone.
*   **Survival:** Flap survival heavily relies on the preservation of the random [[Waldeyer's ring#Blood Supply|blood supply]] along the vascular pedicle.

When planning a flap, the surgeon must account for two types of movement:
1.  **Primary movement:** The actual movement of the flap into the defect.
2.  **Secondary movement:** The movement and displacement of the surrounding tissue required to close the secondary defect (the area originally occupied by the flap).

> [!warning] Diagram Alert
> primary and secondary movement of an advancement flap

##### Types of Skin Flaps
Flaps are broadly categorized by their method of tissue movement. 

*Mnemonic to remember flap types:* **ART**
*   **A**dvancement 
*   **R**otation
*   **T**ransposition

**1. Advancement flap**
*   Involves linear movement of tissue directly forward into a defect without any lateral rotation.
*   *Example:* Single arm advancement flap.

**2. Rotation flap**
*   Involves the pivoting of a tissue flap over a fixed point to close an adjacent defect.
*   *Examples:* O-Z rotation flap, Dorsal nasal rotation flap.

**3. Transposition flap**
*   The flap is elevated, transposed over intervening normal tissue, and sutured into the primary defect. 
*   *Key Principle:* The tension vector is redirected across the closure of the secondary defect. The key suture closes the secondary defect, lifting the flap into position over the primary defect.
*   *Examples:*
    *   **Rhombic flap:** The prototype transposition flap (Variants include the Lindberg flap, modifications of Defourmental, and the Webster 30-degree flap).
    *   **Bilobed flap**
    *   **Nasolabial flap** / **Melolabial flap**
    *   **Banner flap**

> [!warning] Diagram Alert
> geometric design of a rhombic transposition flap including the primary and secondary defects

**4. Z-plasty**
*   A tissue-rearranging technique primarily used for scar revision.
*   **Functions:** Alters the direction of the scar and lengthens a contracted scar.
*   **Geometry:** The central scar acts as the common diagonal. Two triangular flaps are lifted and transposed. A single Z-plasty with a 60-degree angle results in approximately **75% increased tissue length**.

> [!warning] Diagram Alert
> geometric design of a 60 degree z-plasty and resulting transposition

---

#### Skin Grafts
**Definition:** A skin graft is a segment of tissue entirely separated from its donor site blood supply and transplanted to a recipient site. It relies entirely on the recipient bed for vascularization and nutrients.

##### Types of Grafts

**1. Full-thickness skin graft (FTSG)**
*   Includes the entire [[epidermis]] and dermis.
*   *Technique:* The skin is excised, carefully defatted, trimmed to fit the defect, anchored in place with peripheral and basting sutures, and secured with a tie-over dressing.
*   *Common Donor Sites:* Preauricular cheek, postauricular crease, conchal bowl, upper eyelid, upper inner arm, and clavicle.
*   *Mnemonic for FTSG facial donor sites:* **CUP** (**C**onchal bowl, **U**pper eyelid, **P**reauricular/Postauricular crease).

**2. Split-thickness skin graft (STSG)**
*   Includes the epidermis and a variable portion of the dermis.
*   *Technique:* Can be harvested freehand with a scalpel or a handheld Weck blade using guards to determine thickness. Larger grafts are obtained using a power dermatome. Grafts can be meshed to cover larger defects.
*   *Common Donor Site:* The mastoid process is an excellent source (hair will regrow and hide the wound; hairs transferred in the graft lack their bulb and will not persist).

**3. Composite graft**
*   Consists of skin and an underlying structure, most commonly cartilage.
*   *Indication:* Predominantly used to repair full-thickness alar rim defects. 
*   *Disadvantage:* Increased nutrient requirements make these grafts more susceptible to necrosis and failure.

**4. Free cartilage graft**
*   Utilized for structural reconstruction of the ear, nasal ala, or nasal tip.

---

#### Comparison of Graft Types

| Feature | Full-thickness skin graft (FTSG) | Split-thickness skin graft (STSG) |
| :--- | :--- | :--- |
| **Tissue Components** | Epidermis + full Dermis | Epidermis + partial Dermis |
| **Cosmetic Match** | Excellent (better texture and color) | Poor |
| **Skin Appendages** | Maintained (sweat glands, sebaceous) | Lacking |
| **Survival Rate** | Lower (higher metabolic demand) | Higher (lower metabolic demand) |
| **Wound Contraction** | Lower | Higher |
| **Donor Site Management** | Requires primary repair/closure | Heals by re-epithelialization |
| **Indications** | Facial defects, areas requiring high cosmesis | Poorly vascularized beds, large body/extremity defects |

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
