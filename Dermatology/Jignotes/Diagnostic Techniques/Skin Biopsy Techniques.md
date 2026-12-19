---
status: pending
tags: []
subject: Dermatology
topic: Diagnostic Techniques
up: 15
---

# Skin Biopsy Techniques

A skin biopsy is an essential diagnostic procedure used to procure cutaneous tissue for histopathological examination, [[immunofluorescence]], electron microscopy, or microbial culture. 

> [!warning] Diagram Alert
> A flowchart illustrating the decision-making process for choosing a biopsy type based on lesion characteristics (e.g., superficial vs. deep, benign vs. suspected melanoma)

#### Primary Skin Biopsy Techniques

The choice of biopsy depends on the location, depth, and clinical suspicion of the skin lesion.

##### 1. Shave Biopsy
*   **Definition:** Removal of the protruding portion of a skin lesion using a horizontal slice. 
*   **Indications:** Ideal for elevated, exophytic, or pedunculated lesions confined to the [[epidermis]] or papillary dermis (e.g., [[seborrheic keratosis]], warts, [[Fibroepithelial Polyps|skin tags]]).
*   **Method:** A No. 15 scalpel blade or a flexible razor blade is used with a sweeping stroke. 
*   **Saucerization (Deep Shave):** A variation that scoops out a deeper portion of the skin, frequently used for macular or indurated lesions like atypical nevi. 
*   **Hemostasis:** Usually achieved with a topical agent like aluminum chloride solution (35%) or light electrocautery.
*   *Contraindication:* Suspected [[malignant melanoma]], as it may transect the base of the tumor, making Breslow depth (tumor thickness) impossible to measure.

##### 2. Punch Biopsy
*   **Definition:** A cylindrical core of tissue is removed using a circular blade (trephine) ranging from 2 mm to 6 mm.
*   **Indications:** Used for dermal and superficial subcutaneous lesions, inflammatory dermatoses, and hair disorders. 
*   **Method:** 
    *   The skin is stretched *perpendicular* to the relaxed skin tension lines before cutting.
    *   The dermatologic punch is placed perpendicular to the skin and rotated back and forth, advancing to the hub (reaching the subcutaneous fat).
    *   When the skin tension is released, the resulting defect is elliptical, allowing for easier, puckering-free linear closure with sutures.
    *   Defects <4 mm can often be left to heal by secondary intention.

##### 3. Excisional Biopsy
*   **Definition:** Complete surgical removal of the entire clinical lesion along with a margin of normal skin.
*   **Indications:** The gold standard for any pigmented lesion suspicious for malignant melanoma. Also used for subcutaneous nodules (e.g., [[lipoma]], [[epidermal inclusion cyst]]) or deep dermal tumors.
*   **Method:** A fusiform (elliptical) incision is designed with a 3:1 length-to-width ratio and 30-degree apical angles to prevent standing cutaneous cones (dog ears). It is typically closed primarily using layered sutures. 

##### 4. Incisional Biopsy
*   **Definition:** Removal of only a portion of a large lesion. 
*   **Indications:** When the lesion is too large or situated in a cosmetically sensitive area making complete excision impractical before confirming a diagnosis (e.g., large plaques, extensive ulcers).

##### 5. Wedge Biopsy
*   **Definition:** A deep, wide incisional biopsy.
*   **Indications:** Essential for the diagnosis of deep inflammatory conditions like panniculitis (e.g., [[erythema nodosum]]) or deep fasciitis.
*   **Method:** An elliptical incision is made narrow at the surface and wider/deeper into the subcutaneous fat to assure adequate sampling of deep vessels and septa/lobules.

##### 6. Snip Biopsy
*   **Definition:** Snipping the base of a lesion using Iris scissors or Gradle scissors.
*   **Indications:** Filiform or pedunculated lesions like acrochordons (skin tags). Can often be done without local anesthesia.

#### Specialized Biopsy Techniques 

*   **Narrow-hole Extrusion Technique:** Uses a small punch biopsy to create a surface portal through which larger benign subcutaneous growths (like a lipoma) can be loosened and extruded, resulting in a minimal surface scar.
*   **Tyler Technique:** Used for [[Alopecia Areata|alopecia]] biopsies. A single punch biopsy specimen is bisected vertically. One half is kept for vertical sectioning, and the other half is transected horizontally 1 mm above the fat for transverse sectioning, yielding maximum anatomical data.

#### Selection of the Biopsy Site
Choosing the correct site guarantees a higher diagnostic yield:
*   **For inflammatory lesions:** Biopsy a fresh, fully developed, typical lesion. Avoid old, excoriated, or resolving lesions. 
*   **For vesicular/bullous lesions:** Biopsy a fresh, intact blister. Include the edge of the blister and adjacent normal skin to evaluate the level of split accurately.
*   **For ulcers:** Take the biopsy from the active, advancing border (edge) rather than the necrotic center. 
*   **Sites to avoid (if possible):** Lower legs (slow healing, high risk of venous stasis), upper chest/back (high risk of [[keloid]] formation), and areas over bony prominences.

#### Tissue Processing & Fixatives

Handling tissue correctly after excision is as critical as the surgical technique. Tissue must *never* be crushed with forceps to avoid crush artifact. 

| Investigation Type | Preferred Fixative / Medium |
| :--- | :--- |
| **Light Microscopy (H&E Stain)** | 10% Formalin |
| **Direct Immunofluorescence (DIF)** | Michel's medium (or normal saline soaked gauze for very short transport) |
| **Electron Microscopy** | Glutaraldehyde |
| **Microbial Culture** | Normal saline (without preservatives) |

> **Mnemonic for Biopsy Fixatives:**
> **F**at **H**ippos **M**ove **I**n **G**iant **E**nclosures, **S**eeking **C**arrots!
> * **F**ormalin ➔ **H**istology 
> * **M**ichel's ➔ **I**mmunofluorescence
> * **G**lutaraldehyde ➔ **E**lectron Microscopy
> * **S**aline ➔ **C**ulture

#### Complications of Skin Biopsies
*   **Bleeding:** Managed with pressure, aluminum chloride, or sutures. 
*   **Infection:** Low risk (<5%), clean technique is generally sufficient.
*   **Scarring:** Hypertrophic scars or keloids can occur, particularly on the trunk and in susceptible individuals.
*   **Nerve damage:** Caution is needed when performing deep biopsies near anatomical danger zones (e.g., temporal branch of the facial nerve, spinal accessory nerve).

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
