---
status: pending
tags: []
subject: Dermatology
topic: Vesiculobullous Disorders
up: 34
---

# Pemphigus Vulgaris

### Etiology and Pathogenesis

Pemphigus vulgaris (PV) is a severe, chronic, autoimmune blistering disease affecting the skin and mucous membranes. 

*   **Target Antigens:** The disease is mediated by circulating IgG autoantibodies directed against desmosomal glycoproteins, primarily Desmoglein 3 and Desmoglein 1. 
*   **Mechanism:** The binding of these autoantibodies causes a loss of cell-to-cell adhesion among keratinocytes—a process called acantholysis. 
*   **Result:** This structural failure leads to the formation of intraepidermal blisters just above the basal layer.

### Clinical Features

*   **Cutaneous Lesions:** PV is characterized by the sudden appearance of flaccid bullae that arise on normal-appearing or erythematous skin. These fragile blisters rupture rapidly to form painful, weeping, non-healing erosions covered with hemorrhagic crusts. 
*   **Mucosal Involvement:** Mucosal lesions are a hallmark of the disease. Painful oral erosions are almost universally present (seen in 90-95% of patients) and frequently precede or accompany the onset of cutaneous lesions. Other mucous membranes (pharynx, larynx, conjunctiva, genitalia) may also be affected.
*   **Sites of Predilection:** Scalp, face, trunk, flexures (axillae and groin), and the oral cavity.
*   **Variant:** [[Pemphigus vegetans]] is a localized variant of PV characterized by the formation of proliferative, cauliflower-like vegetative masses and pustules in intertriginous areas (body folds).

### Clinical Signs

*   **[[Pemphigus Vulgaris|Nikolsky's sign]]:** Positive. Applying uniform, tangential pressure with a finger on apparently normal skin or near a bulla causes separation of the upper epidermal layers, resulting in denudation of the skin.
*   **Bulla spread sign (Asboe-Hansen sign):** Positive. Unidirectional vertical pressure applied to the roof of an intact blister causes the fluid to dissect the epidermis and extend the blister laterally into adjacent unblistered skin.

### Investigations and Diagnosis

> [!warning] Diagram Alert
> histopathology of pemphigus vulgaris showing suprabasal split and row of tombstones appearance

*   **[[Tzanck smear]]:** A cytodiagnostic smear taken from the floor of a freshly ruptured blister and stained with Giemsa. It reveals characteristic acantholytic cells (Tzanck cells)—large, rounded keratinocytes with a large basophilic nucleus, prominent nucleoli, and a condensed peripheral rim of eosinophilic cytoplasm (perinuclear halo).
*   **Histopathology:** Demonstrates an intraepidermal, suprabasal cleft caused by acantholysis. The basal epidermal cells remain attached to the basement membrane via intact hemidesmosomes, creating the classic "**row of tombstones**" appearance. 
*   **Direct Immunofluorescence (DIF):** This is the investigation of choice. It shows intercellular deposition of [[IgG]] and the pivotal complement component C3 in the lower epidermis, forming a pathognomonic "**fish-net pattern**".
*   **Indirect Immunofluorescence (IIF):** Detects circulating IgG antibodies directed against the intercellular cementing substance in the patient's serum, with titers generally proportional to disease severity.

### Differential Diagnosis

The primary differential diagnosis for PV is [[Bullous Pemphigoid]], which must be clearly distinguished to guide treatment.

| Feature | Pemphigus Vulgaris | Bullous Pemphigoid |
| :--- | :--- | :--- |
| **Age of Onset** | Younger (typically 40-60 years) | Elderly (60-80 years) |
| **Blister Morphology** | Flaccid bullae that rupture easily | Tense, large hemorrhagic bullae |
| **Mucosal Involvement** | Universally present (90-95%) | Infrequent (10-20%) |
| **Clinical Signs** | Nikolsky's sign and Bulla spread sign POSITIVE | Both signs NEGATIVE |
| **Level of Split** | Intraepidermal (suprabasal) | Subepidermal |
| **Tzanck Smear** | Acantholytic cells present | Eosinophils present |
| **Direct Immunofluorescence** | Intercellular IgG/C3 ("fish-net pattern") | Linear IgG/C3 deposit at dermoepidermal junction |

### Treatment and Management

Patients with extensive Pemphigus Vulgaris are seriously ill and require aggressive specific therapy alongside meticulous supportive care.

**Supportive Care:**
*   Barrier nursing to prevent secondary infections.
*   Maintenance of fluid and electrolyte balance.
*   Prophylactic or therapeutic use of systemic antibiotics (for suspected septicemia) and anticandidal agents.
*   Local hygiene with antiseptic mouthwashes or viscous lidocaine for painful oral erosions.

**Pharmacotherapy:**
*   **Corticosteroids:** The mainstay of treatment. Administered in high doses (e.g., Oral Prednisolone 80–120 mg daily or IV Dexamethasone/Betamethasone) to arrest blister formation and bring active disease under control. Must monitor for complications (hypertension, diabetes, osteoporosis).
*   **Immunosuppressive Adjuvants:** Used as steroid-sparing agents. Options include [[Azathioprine]], [[Methotrexate]], or [[Cyclophosphamide]] (monitor for side effects like hemorrhagic cystitis).
*   **Biologicals:** [[Rituximab]], a monoclonal antibody inhibiting CD20 on B cells, is highly effective for moderate to severe cases.
*   **Other Modalities:** Plasmapheresis (to rapidly remove circulating autoantibodies) and Dexamethasone-Cyclophosphamide Pulse (DCP) therapy.

### Mnemonic for Pemphigus Vulgaris
Remember **PV is SUPER BAD**:
*   **S**uprabasal split
*   **U**lcers/erosions in the mouth
*   **P**ositive Nikolsky sign
*   **E**pidermal IgG (fish-net pattern)
*   **R**ow of tombstones
*   **B**ullae are flaccid
*   **A**cantholysis
*   **D**esmoglein 3 & 1 (autoantibodies)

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
