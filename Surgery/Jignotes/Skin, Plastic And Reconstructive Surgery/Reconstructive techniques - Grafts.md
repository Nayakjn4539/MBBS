---
status: pending
tags: []
subject: Surgery
topic: Skin, Plastic And Reconstructive Surgery
up: 75
---
# Reconstructive techniques - Grafts

### **Reconstructive Techniques: Skin Grafts**

**Definition**
A skin graft is a segment of dermis and epidermis that has been completely detached from its blood supply and donor site and transferred to a recipient site. Unlike a flap, a graft relies entirely on the blood supply of the recipient wound bed (wound bed vascularity) for its survival (revascularization).

---

### **Classification of Grafts**

#### **1. Based on Donor Source**
| Type | Source | Example |
| :--- | :--- | :--- |
| **Autograft** | From the same individual | Thigh skin to leg wound |
| **Isograft** | From a genetically identical individual | Identical twin |
| **Allograft** (Homograft) | From a different individual of the same species | Cadaveric skin |
| **Xenograft** (Heterograft) | From a different species | Porcine (pig) skin |

#### **2. Based on Thickness**
There are two main types of skin autografts based on the amount of dermis included:

**A. Split-Thickness Skin Graft (STSG)**
*   **Also known as:** Thiersch graft.
*   **Composition:** Contains the **epidermis** and a variable portion of the **dermis** (thin, intermediate, or thick).
*   **Harvesting:**
    *   Harvested using a **Humby’s knife**, **Watson knife**, or an electric/air-powered **dermatome**.
    *   **Meshing:** The graft can be passed through a mesher to create multiple fenestrations. This increases the surface area (expansion up to 3-6 times) and prevents seroma formation by allowing drainage.
*   **Donor Site:**
    *   Common sites: **Thigh** (anterolateral), arm, back, or buttock.
    *   The donor site retains portions of hair follicles and sweat glands, allowing it to heal by **secondary intention** (re-epithelialization) typically within 10–14 days. It can be reused once healed.
*   **Characteristics:**
    *   **Survival:** Higher chances of "take" (survival) because it is thinner and requires less blood supply initially.
    *   **Contracture:**
        *   **Primary Contracture:** Minimal (shrinkage immediately upon harvesting).
        *   **Secondary Contracture:** Significant (shrinkage during healing at the recipient site).
    *   **Cosmesis:** Poor color match (often hyperpigmented); durability is less than full-thickness grafts.

**B. Full-Thickness Skin Graft (FTSG)**
*   **Also known as:** Wolfe graft.
*   **Composition:** Contains the **epidermis** and the **entire dermis**.
*   **Harvesting:** Usually harvested with a scalpel. Underlying fat must be meticulously trimmed off to ensure graft take.
*   **Donor Site:**
    *   Common sites: **Post-auricular** (behind the ear), **supraclavicular**, groin crease, flexor aspect of the wrist.
    *   The donor site cannot heal spontaneously and must be closed by **primary suturing** (linear closure).
*   **Characteristics:**
    *   **Survival:** Requires a highly vascularized bed; lower take rate compared to STSG.
    *   **Contracture:**
        *   **Primary Contracture:** Significant (due to elastin in the whole dermis).
        *   **Secondary Contracture:** Minimal (maintains size well after healing).
    *   **Cosmesis:** Good color and texture match; includes skin appendages (hair/sweat glands may transfer).
*   **Indications:** Face (eyelids, nose), hands (fingertips), and over joints (to prevent contracture).

**C. Composite Grafts**
*   Contains skin plus another tissue type (e.g., cartilage, fat).
*   **Example:** A wedge from the ear (skin + cartilage) used to reconstruct the nasal ala.

---

### **Physiology of Graft Survival ("Graft Take")**

The process by which a graft re-establishes blood supply occurs in three distinct phases:

1.  **Plasma Imbibition (0–48 hours):**
    *   The graft absorbs plasma and nutrients passively from the recipient bed by capillary action.
    *   The graft appears white and oedematous.
2.  **Inosculation (48–72 hours):**
    *   "Kissing of capillaries." There is a direct alignment and connection between the cut ends of the vessels in the graft and the recipient bed.
    *   The graft begins to look pink.
3.  **Neovascularisation (3–7 days):**
    *   Ingrowth of new capillaries (angiogenesis) into the graft.
    *   The graft establishes a robust circulation.

---

### **Graft Failure**

The most common causes of skin graft failure are:
*   **[[Haematoma]] (Most Common):** Blood collects under the graft, lifting it off the wound bed and preventing revascularization.
*   **Infection:** Particularly by *Beta-haemolytic Streptococcus* or *Pseudomonas* (which produces enzymes that dissolve fibrin).
*   **Shear Forces:** Movement of the graft disrupts delicate new capillary connections.
*   **Poor Recipient Bed:** Grafts will **not** take on:
    *   Exposed bone (without periosteum).
    *   Exposed tendon (without paratenon).
    *   Exposed cartilage (without perichondrium).
    *   Heavily irradiated tissue.

---

### **Techniques and Tips**

*   **Tie-over dressing:** Used for FTSG or grafts in mobile areas. Long sutures from the wound edge are tied over a bolus of gauze/cotton to press the graft firmly against the bed and prevent shearing.
*   **Meshing:** Used in STSG to cover large areas (e.g., burns) when donor skin is limited. A machine cuts slits in the graft, allowing it to expand like a net.
*   **Storage:** Harvested skin can be stored in saline-soaked gauze at 4°C for up to 21 days (delayed grafting).

> [!warning] Diagram Alert
> Illustration comparing the layers of skin included in Split-Thickness vs. Full-Thickness skin grafts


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
