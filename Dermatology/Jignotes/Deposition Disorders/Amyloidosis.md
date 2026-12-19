---
status: pending
tags: []
subject: Dermatology
topic: Deposition Disorders
up: 230
---

# Amyloidosis

**Amyloid** is an abnormal, fibrillar [[Protein|protein]] that accumulates in various tissues, including the skin. It has an eosinophilic, homogeneous, and hyaline appearance and represents beta-pleated sheet forms of host-synthesized molecules processed into this configuration by host cells. 
*   **Composition:** All forms of amyloid consist of three components: protein-derived amyloid fibers, **amyloid P component** (SAP - makes up ~15% of amyloid), and ground substance.

> [!warning] Diagram Alert
> Microscopic view of amyloid deposits in the papillary dermis showing homogeneous, fissured eosinophilic masses

#### **Histopathology and Staining Characteristics**
*   **Congo red stain**: Stains amyloid positive. Exhibits characteristic **apple-green birefringence** under polarized light.
*   **Crystal violet** / **Cresyl violet**: Shows **metachromasia** (stains purple).
*   **Thioflavin T**: Yields positive fluorescence.
*   **Cotton dyes** (Dylon, Pagoda red, RIT Scarlet No. 5): Stains an intense, bright orange or pink.
*   **Periodic acid-Schiff (PAS) stain**: Weakly positive and **diastase resistant**.
*   **Potassium permanganate test**: Secondary systemic amyloid (AA) loses its birefringence after treatment, whereas primary systemic amyloid (AL) and localized cutaneous amyloid do not.

---

### **Systemic Amyloidosis**

Systemic forms involve multiple organs and are related to the overproduction of a host protein that cannot be adequately excreted or metabolized. 

#### **1. Primary Systemic Amyloidosis (AL Amyloidosis)**
*   **Etiology:** Associated with an occult plasma cell dyscrasia or [[multiple myeloma]]. The amyloid fibril proteins are derived from immunoglobulin light chains (usually the lambda subtype).
*   **Organ Involvement:** Kidneys, liver, [[heart]], [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], peripheral nerves, and skin.
*   **Cutaneous Manifestations:**
    *   **Pinch purpura**: Due to amyloid deposition in the [[blood vessels]] of the skin (especially the periorbital region), rendering them fragile to minor trauma.
    *   Waxy, purpuric papules, nodules, or plaques.
    *   **[[Macroglossia]]**: Enlarged [[tongue]] with furrows, papules, and indentations from teeth laterally. It occurs in at least 20% of patients and can lead to [[dysphagia]].
    *   **Bullous amyloidosis**: Skin fragility and tense, hemorrhagic, or clear bullae appearing at sites of trauma.
*   **Prognosis:** Poor. Patients presenting with neurologic findings survive longer than those presenting with cardiac disease.

#### **2. Secondary Systemic Amyloidosis (AA Amyloidosis)**
*   **Etiology:** Caused by chronic infections (e.g., [[tuberculosis]], osteomyelitis) or chronic inflammatory processes (e.g.,[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]], [[ankylosing spondylitis]], [[inflammatory bowel disease]]).
*   **Pathogenesis:** The precursor protein is **serum amyloid A** (SAA), an acute-phase reactant that is chronically elevated and processed into AA amyloid in affected tissues.
*   **Organ Involvement:** Kidneys, [[Adrenal Glands - Anatomy and Physiology|adrenal glands]], liver, and [[spleen]].
*   **Cutaneous Manifestations:** Clinically, the skin is NOT involved. However, a skin biopsy will detect amyloid deposits around dermal blood vessels (perivascularly).

#### **3. Dialysis-Associated Amyloidosis**
*   **Etiology:** Due to excess **Î²2-microglobulin** in patients with severe [[Acute renal failure|renal failure]] on long-term hemodialysis (usually >15 years).
*   **Manifestations:** Primarily affects the synovium (causing [[carpal tunnel syndrome]], [[trigger finger]], and spondyloarthropathy). Rarely, it involves the skin, presenting as subcutaneous tumors (often on the buttocks overlying the sacrum) or lichenoid papules. 
*   **Treatment:** High-flux dialysis or [[kidney transplantation]].

---

### **Localized Cutaneous Amyloidosis**

In localized forms, the amyloid deposits are restricted to a single tissue (the skin) without systemic organ involvement.

| **Type** | **Pathogenesis & Source** | **Clinical Features** | **Histopathology** |
| :--- | :--- | :--- | :--- |
| **Macular Amyloidosis** | Derived from degenerated [[keratinocytes]] (secondary to epidermal damage/apoptosis). | Poorly delineated, hyperpigmented, reticulated (ripple pattern) macules. Pruritic. Classic site: Upper back/interscapular area. | Amorphous, fissured, faintly eosinophilic deposits in the papillary dermis. Melanin deposits are classically present within the amyloid. |
| **Lichen Amyloidosis** | Derived from degenerated keratinocytes. | Discrete, highly pruritic, hyperkeratotic, hyperpigmented papules that can coalesce into plaques. Classic site: Shins and extensor surfaces of extremities. | Similar to macular but larger deposits. Overlying [[epidermis]] shows hyperkeratosis and irregular acanthosis (saw-toothed rete ridges). |
| **Nodular Amyloidosis** | Derived from local plasma cell infiltration (AL amyloid). Essentially an isolated plasmacytoma. | Single or multiple waxy nodules (1-3 cm) often on the face or legs. May have an atrophic center or purpura. | Diffuse amyloid deposits in the reticular dermis and subcutis with marked plasma cell infiltrate. |

#### **Additional Details on Localized Cutaneous Amyloidosis**

**Macular and Lichen Amyloidosis**
*   **Friction & Pruritus:** Intense rubbing and scratching play a major role in the pathogenesis. The overlying epidermis frequently shows focal necrotic keratinocytes in the basal cell layer.
*   **Diagnosis:** Histology is diagnostic. In difficult cases, immunoperoxidase for keratin will stain the amyloid deposits, confirming primary cutaneous amyloidosis.
*   **Direct Immunofluorescence (DIF):** May demonstrate [[immunoglobulins]] (usually IgM) in a globular pattern. This is due to passive absorption by apoptotic keratinocytes, not specific immune deposition.

**Nodular Amyloidosis**
*   **Progression Risk:** About 7% of cases may progress to systemic amyloidosis, so patients must be regularly evaluated for systemic progression.
*   **Treatment:** Physical removal or destruction of the lesion with shave removal and destruction of the base.

---

### **Mnemonic for Amyloid Stains**
**"Congo Apples are Purple Crystals"**
*   **Congo** red -> **Apple**-green birefringence
*   **Crystal** violet -> **Purple** (metachromasia)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
