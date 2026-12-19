---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 502
---

# Epidermolysis Bullosa

### Definition and Pathophysiology
*   Epidermolysis bullosa (EB) is a group of rare, inherited diseases characterized by a profound tendency to develop blistering resulting from minor friction or mechanical trauma to the skin.
*   The primary defect lies in the complex network of structural proteins that anchor the layers of the skin together.
*   Because of this impaired structural integrity, even the slightest pressure can cause blister formation, resulting in the skin lifting off and leaving raw, eroded, and extremely painful areas.

### Clinical Features
*   The hallmark of the disease is the tendency to develop blisters on trivial injury, predominantly at sites of trauma.
*   **Mucocutaneous signs:** Patients exhibit extreme skin fragility. Bullae can be nonhemorrhagic, hemorrhagic, or flaccid depending on the subtype.
*   **Oral and GI involvement:** The mucous membranes are frequently involved. Bullae can form on the tongue, making oral hygiene difficult because even mild physical trauma (e.g., tooth brushing) can produce intraoral blisters. Involvement of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] can lead to severe esophageal strictures and profound problems with nutrition.
*   **Other features:** The teeth and eyes often require special care. Mobility issues are common due to pain and scarring. Severe forms can lead to the loss of nails and limb contractures.

> [!warning] Diagram Alert
> Anatomy of the skin layers (Epidermis, Lamina Lucida, Sublamina Densa, Dermis) showing the exact cleavage/split levels for the different subtypes of Epidermolysis Bullosa

### Classification and Subtypes
Subtypes are classified based on the inheritance pattern, the gene defects, the clinical features, and the specific level in the skin where the structural defect and subsequent split occur.

| **Subtype** | **Inheritance** | **Age of Onset** | **Skin Lesions & Healing Characteristics** | **Other Distinctive Features** |
| :--- | :--- | :--- | :--- | :--- |
| **EB simplex** | Autosomal dominant inheritance | Early childhood | Nonhemorrhagic bullae; heals *without* scarring | Minimal scarring overall |
| **Junctional EB** | Autosomal recessive inheritance | At birth | Large flaccid bullae; heals slowly | Presence of periorificial granulation tissue |
| **Dominant dystrophic EB** | Autosomal dominant inheritance | At birth, infancy | Hemorrhagic blisters; heals with *some* scarring and [[milia]] | Localized involvement primarily of trauma-prone sites |
| **Recessive dystrophic EB** | Autosomal recessive inheritance | At birth | Hemorrhagic blisters; heals with severe scarring and milia | Generalized involvement; characteristic loss of nails |
| **Kindler syndrome** | Autosomal recessive inheritance | At birth or early infancy | Blistering on trauma-prone areas | Predominant acral involvement, nail dystrophy, and poikiloderma |

*Mnemonic to remember inheritance patterns:* 
**S**implex and **D**ominant Dystrophic are **Autosomal Dominant** (Think: "**S**uper **D**ominant"). The other three major forms (Junctional, Recessive Dystrophic, and Kindler) are Autosomal Recessive.

### Diagnosis
*   A skin biopsy is strictly required to establish the diagnosis and identify the precise ultrastructural level of the split in the skin (e.g., intraepidermal vs. junctional vs. dermal).

### Management and Treatment
Management is primarily supportive, requiring a highly coordinated multidisciplinary approach and specialized nursing care.
*   **General Care & Prevention:**
    *   Meticulous and gentle handling of the infant/child is crucial to prevent further blistering.
    *   Avoidance of friction and physical trauma.
    *   Use of soft, well-ventilated shoes and loose-fitting clothing.
*   **Medical Therapy:**
    *   Prompt and appropriate use of systemic or topical antibiotics for open blisters and infected cutaneous lesions.
*   **Surgical Interventions:**
    *   Surgical release of fused digits (to correct pseudosyndactyly).
    *   Surgical correction of limb contractures.
    *   Dilatation or surgery for esophageal strictures to ensure adequate nutritional intake.
*   **Emerging Therapies:**
    *   [[Gene therapy and application of genetics in medicine|Gene therapy]].
    *   Intradermal collagen 7 injections.
    *   Stem cell transplantation.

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
