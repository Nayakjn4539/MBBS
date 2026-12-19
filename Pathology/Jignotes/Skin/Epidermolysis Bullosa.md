---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 933
---

# Epidermolysis Bullosa

*Please note: The provided sources do not contain information regarding Epidermolysis Bullosa. The following comprehensive medical notes are drawn from external medical knowledge, which you may want to independently verify.*

### Epidermolysis Bullosa (EB)

**Definition & Overview**
Epidermolysis Bullosa is a rare, heterogeneous group of inherited blistering skin disorders characterized by severe structural fragility of the skin and mucosal surfaces. Patients develop fluid-filled blisters and erosions in response to minor mechanical friction or trauma. 

**Pathophysiology**
The condition arises from genetic mutations affecting the structural proteins that hold the epidermis and dermis together at the dermoepidermal junction (DEJ) and the basement membrane zone (BMZ). Without these functional anchoring proteins, minor shearing forces cause the tissue layers to separate, filling with fluid to form blisters.

---

### Classification and Molecular Basis

The classification of Epidermolysis Bullosa is primarily based on the ultrastructural level of tissue cleavage (blister formation) within the skin.

| EB Subtype | Level of Cleavage | Defective Protein | Mutated Gene(s) | Inheritance Pattern |
| :--- | :--- | :--- | :--- | :--- |
| **Simplex (EBS)** | Intraepidermal (basal keratinocytes) | Keratin 5, Keratin 14 | *KRT5*, *KRT14* | Mostly Autosomal Dominant |
| **Junctional (JEB)** | Lamina lucida | Laminin 332, Collagen XVII (BPAG2) | *LAMA3*, *LAMB3*, *LAMC2*, *COL17A1* | Autosomal Recessive |
| **Dystrophic (DEB)** | Sublamina densa (upper dermis) | Collagen VII (anchoring fibrils) | *COL7A1* | Autosomal Dominant or Recessive |
| **Kindler Syndrome** | Mixed levels | Kindlin-1 | *FERMT1* | Autosomal Recessive |

> [!warning] Diagram Alert
> flowchart showing the microscopic layers of the skin basement membrane zone and pointing to the exact cleavage planes corresponding to simplex junctional and dystrophic epidermolysis bullosa

---

### Clinical Features

**1. Epidermolysis Bullosa Simplex (EBS)**
*   Usually the mildest form of the disease.
*   Blisters heal **without scarring** because the cleavage is superficial (within the epidermis).
*   *Weber-Cockayne type*: Localized primarily to the palms and soles, worsening with sweating and friction.

**2. Junctional Epidermolysis Bullosa (JEB)**
*   Moderate to severe blistering.
*   Prominent mucosal involvement (oral cavity, respiratory tract) and enamel hypoplasia (pitting of teeth).
*   *Herlitz type (severe generalized JEB)*: Highly lethal in early infancy due to overwhelming sepsis, fluid loss, and severe respiratory tract blistering.

**3. Dystrophic Epidermolysis Bullosa (DEB)**
*   Blisters heal with severe scarring because the damage is deep in the dermis.
*   **Complications of Recessive DEB (RDEB)**: 
    *   Extensive scarring leads to joint contractures and fusion of digits, known as pseudosyndactyly (classic "mitten deformities").
    *   Severe mucosal involvement leads to esophageal strictures and chronic malnutrition.
    *   Formation of [[milia]] (small epidermal cysts) in healed areas.

**4. Kindler Syndrome**
*   Blistering at multiple levels.
*   Progressive poikiloderma (mottled pigmentation), severe photosensitivity, and varying degrees of mucosal strictures.

---

### Mnemonic

To easily remember the subtypes, the level of cleavage, and the associated proteins, remember **"S.J.D."**:
*   **S**implex = **S**hallow/Surface (Basal cells). Defect in **K**eratins (**K**eeps the surface intact).
*   **J**unctional = **J**ust in the middle (Lamina lucida). Defect in **L**aminin.
*   **D**ystrophic = **D**eep & **D**estructive (Sublamina densa). Defect in Collagen **VII** (Think: *"Collagen SEVEN secures the skin to HEAVEN"*—the strongest deepest anchors. When destroyed, you get deep scars!).

---

### Diagnosis 

*   **Skin Biopsy**: A fresh, mechanically induced blister must be taken (usually via rubbing normal-appearing skin with a pencil eraser until a microscopic blister forms).
*   **Immunofluorescence Mapping (IFM)**: The **gold standard** for diagnosis. Employs a panel of monoclonal antibodies against specific basement membrane proteins to pinpoint the level of cleavage and identify the exact absent/deficient protein.
*   **Transmission Electron Microscopy (TEM)**: Directly visualizes the ultrastructure of the skin. Can physically confirm the absence of anchoring fibrils or hemidesmosomes.
*   **[[Molecular Diagnostics|Genetic Testing]] / Mutation Analysis**: Essential for confirming the exact genetic defect, defining the inheritance pattern, and facilitating prenatal genetic counseling.

---

### Complications & Prognosis

*   **Malignancy**: Patients with severe RDEB have an extremely high risk of developing early-onset, highly aggressive [[Squamous Cell Carcinoma]] (SCC) in areas of chronic blistering and scarring. This is a leading cause of mortality in early adulthood.
*   **Infections**: Chronic open wounds serve as entry portals for [[Staphylococcus aureus]] and *Pseudomonas*, predisposing patients to life-threatening sepsis.
*   **Nutritional Failure**: Esophageal blistering and strictures cause severe [[dysphagia]], leading to malnutrition, anemia, and growth restriction.

---

### Management Principles

Currently, there is no definitive cure for Epidermolysis Bullosa. Management is strictly multidisciplinary and supportive.
*   **Wound Care**: Use of non-adherent, silicone-based dressings. Daily monitoring for signs of localized infection. Do not use standard medical tape, as removal will strip the skin.
*   **Nutritional Support**: Often requires a gastrostomy tube (G-tube) placement to bypass esophageal strictures and ensure adequate caloric intake for wound healing.
*   **Surgical Intervention**: Esophageal dilation for strictures; hand surgeries to surgically release pseudosyndactyly (though recurrence is very common).
*   **Oncologic Surveillance**: Aggressive full-body skin exams to detect Squamous Cell Carcinoma early.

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
