---
status: pending
tags: []
subject: Surgery
topic: Skin, Plastic And Reconstructive Surgery
up: 72
---

# Surgical Treatment of Burns

The surgical management of burns is critical for survival, function, and cosmetic outcome. It involves the removal of dead tissue (eschar), the release of constricting tissue, and the resurfacing of the wound.

## 1. Emergency Decompression Procedures
In the acute phase, deep circumferential burns can act like a tourniquet, restricting blood flow or respiration.

### [[Burns - treatment#Escharotomy|Escharotomy]]
*   **Indication:** Circumferential full-thickness burns causing [[compartment syndrome]] or respiratory compromise.
*   **Pathophysiology:** The rigid, leathery **eschar** (dead tissue) cannot expand as edema develops, leading to increased compartment pressure (>30 mmHg).
*   **Procedure:**
    *   Incisions are made through the eschar (burnt skin) down to the subcutaneous fat to release pressure.
    *   It is usually done along the mid-lateral or mid-medial lines of the limbs.
    *   **Crucial:** The incision extends *only* through the eschar, not the deep fascia (unless combined with fasciotomy).
*   > [!warning] Diagram Alert
> Illustration of escharotomy incision lines on the chest (checkerboard pattern) and limbs

### Fasciotomy
*   **Indication:** Used when compartment pressure remains high despite escharotomy, or in high-voltage electrical burns where muscle damage and edema occur beneath the deep fascia.
*   **Procedure:** The incision is deepened through the superficial and deep fascia to expose and release the muscle compartments.

---

## 2. Burn Wound Excision (Debridement)
Removal of necrotic tissue is essential to prevent sepsis (the most common cause of late death in burns) and prepare the bed for grafting.

### Principles of Excision
*   **Timing:** Early excision (within 48 hours to 5 days) is preferred to reduce infection risk and hospital stay.
*   **Staged Excision:** For large burns, surgery is often performed in stages (e.g., 20% TBSA at a time) to manage blood loss and physiological stress.
*   **Haemostasis:** The "keystone" of burn surgery is control. Massive blood loss can occur. The anaesthetist must monitor acid-base balance, clotting, and core temperature (must be >36°C to prevent coagulopathy).

### Techniques
1.  **Tangential Excision:**
    *   Sequential shaving of thin layers of eschar until a viable, bleeding dermal bed is reached.
    *   Best for deep dermal burns.
2.  **Fascial Excision:**
    *   Excision down to the deep fascia.
    *   Used for full-thickness burns or when the subcutaneous fat is non-viable.
    *   Less bleeding but worse cosmetic contour (loss of fat).

**Intra-operative Adjuncts:**
*   **Tumescence fluid:** Infiltration of saline with adrenaline under the burn site to minimize bleeding.
*   **Topical Adrenaline:** Applied to the excised bed to control capillary ooze.

---

## 3. Wound Coverage and Resurfacing
Once the wound bed is clean and viable, it must be closed.

### A. Skin Grafts
Tissue transferred from a donor site to a recipient site without its own blood supply; it relies on the recipient bed for revascularization.

| Feature | Split-Thickness Skin Graft (STSG) | Full-Thickness Skin Graft (FTSG) |
| :--- | :--- | :--- |
| **Also Known As** | Thiersch graft | Wolfe graft |
| **Composition** | Epidermis + variable part of dermis | Epidermis + *entire* dermis |
| **Common Sites** | Thigh, arm, back | Supraclavicular, groin, post-auricular |
| **Advantages** | Donor site heals spontaneously; can cover large areas | Less secondary contracture; better cosmetic match; retains hair/sweat glands |
| **Disadvantages** | Higher secondary contracture; cosmetically inferior | Donor site must be sutured; limited size; lower "take" rate |
| **Indication** | Resurfacing large burn areas | Face, hands, flexures (where function/cosmesis is vital) |

*   **Meshing:** STSG can be passed through a mesher to expand its surface area (e.g., 1:1.5 or 1:3 ratio) to cover larger defects and allow drainage of fluid/blood.
*   **Harvesting Instruments:** Humby's knife, Watson modification knife, or electric dermatomes (e.g., Brown).

### B. Skin Flaps
Tissue transferred with its own blood supply (pedicle).
*   **Indications:** Used when the wound bed has exposed bone, tendon, or major vessels (grafts will not take on these structures).
*   **Types:**
    *   **Random Flaps:** Based on dermal plexus (e.g., Z-plasty, Rhomboid flap).
    *   **Axial Flaps:** Based on a specific named artery (e.g., Forehead flap, Deltopectoral flap).
    *   **Free Flaps:** Tissue disconnected and reattached via microsurgery (vascular anastomosis) at a distant site.

### C. Skin Substitutes
Used when donor skin is limited (massive burns).
*   **Biological:** Cadaver skin (allograft), pig skin (xenograft), amniotic membrane.
*   **Synthetic/Biosynthetic:** Integra (dermal regeneration template), Biobrane.

---

## 4. Specific Burn Scenarios

### Chemical Burns
*   **Management:** Copious lavage with water is the first step.
*   **Hydrofluoric Acid:** Causes deep tissue necrosis and **hypocalcaemia** (chelates calcium) leading to arrhythmias.
    *   **Treatment:** Topical **Calcium Gluconate** gel. Severe cases may require intra-arterial calcium or excision.
    *   **Surgery:** Early excision is indicated for concentrated acid burns to prevent systemic absorption. Delayed grafting is preferred.

### Electrical Burns
*   **Pathology:** "Iceberg effect"—minimal surface damage but extensive deep muscle necrosis (rhabdomyolysis).
*   **Management:**
    *   Aggressive fluid resuscitation to prevent [[Acute kidney Injury|Acute Tubular Necrosis]] (ATN) from myoglobinuria.
    *   Early **debridement** and **fasciotomy** are often required due to deep muscle swelling.

---

## 5. Late Complications and Reconstruction

### Burn Contractures
*   Scar tissue shortens across joints, limiting movement.
*   **Treatment:**
    *   **Z-plasty:** A transposition flap technique that elongates the scar and breaks up straight lines.
    *   **V-Y plasty:** Another technique for release and elongation.

### [[Pre-Malignant Skin Lesions|Marjolin's Ulcer]]
*   **Definition:** A [[Squamous Cell Carcinoma]] (SCC) developing in a chronic non-healing burn scar or venous ulcer.
*   **Appearance:** Everted, rolled-out edges.
*   **Treatment:** Wide local excision with 2 cm margin. Radiotherapy is generally not effective.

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
