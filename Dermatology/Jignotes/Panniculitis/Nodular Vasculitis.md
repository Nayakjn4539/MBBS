---
status: pending
tags: []
subject: Dermatology
topic: Panniculitis
up: 226
---

# Nodular Vasculitis

### Definition
Nodular vasculitis is a chronic, relapsing form of lobular panniculitis characterized by deep-seated subcutaneous nodules that frequently ulcerate and heal with scarring. When the condition is specifically associated with a hypersensitivity reaction to an underlying [[tuberculosis]] infection, it is historically and clinically referred to as **Erythema Induratum of Bazin** (or simply Bazin's disease). 

### Clinical Features
*   **Morphology:**
    *   Presents as deep-seated, mildly tender or asymptomatic subcutaneous nodules or plaques.
    *   Lesions initially have an erythematous to **bluish-red hue**.
    *   Over time, they tend to become fluctuant and eventually break down to form **ulcers**. 
    *   The ulcers are characteristically "punched out" with a ragged margin.
*   **Healing:** Lesions heal slowly and characteristically leave behind depressed, **atrophic scars**.
*   **Evolution:** Nodules tend to evolve serially or in crops over time.
*   **Sites of Predilection:** 
    *   Typically affects the posterior aspect of the lower legs (**calves**).
    *   Lesions can be unilateral or bilateral.
    *   Rarely involves the anterior shins.
*   **Course:** Chronic and recurrent.

### Etiology and Associations
*   **Tuberculosis (TB):** A strong association exists; [[erythema induratum]] is considered a tuberculid (a hypersensitivity reaction to *[[Mycobacterium tuberculosis]]* antigens).
*   **Vascular findings:** May be associated with [[livedo reticularis]] and [[varicose veins]].
*   **Systemic Involvement:** Usually, there are no systemic symptoms unless active tuberculosis is present elsewhere in the body.

---
💡 **Mnemonic for Nodular Vasculitis / Bazin's Disease: U C BAZIN**
*   **U**lceration (punched-out ulcers are common)
*   **C**alves (posterior leg is the favored site)
*   **B**luish-red nodules
*   **A**trophic scars upon healing
*   **Z**ero systemic symptoms usually (unless active TB is present)
*   **I**nflammation of fat lobules (lobular panniculitis)
*   **N**ecrosis of fat cells
---

### Investigations
1.  **Skin Biopsy:** An incisional biopsy deep into the subcutaneous fat is required to establish the diagnosis. 
    *   *Findings:* Reveals a **lobular panniculitis** with varying degrees of **fat necrosis**. 
    *   *Vascular changes:* A granulomatous vasculitis of the small to medium-sized arterioles in the subcutaneous fat is typical. 
2.  **Evaluating for Tuberculosis:**
    *   Tuberculin skin test ([[Tuberculosis\|Mantoux test]]) or Interferon-gamma release assay (IGRA) to check for TB exposure/infection.
    *   Chest X-ray to rule out active pulmonary TB.
    *   Tissue [[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR) for *Mycobacterium tuberculosis* DNA may be utilized on biopsy specimens.

> [!warning] Diagram Alert
> Histopathology flowchart showing lobular panniculitis with granulomatous vasculitis and fat necrosis leading to the diagnosis of Nodular Vasculitis

### Differential Diagnosis

The primary condition that must be differentiated from nodular vasculitis is [[erythema nodosum]]. 

| Feature | Nodular Vasculitis (Erythema Induratum) | Erythema Nodosum |
| :--- | :--- | :--- |
| **Panniculitis Type** | Lobular panniculitis | Septal panniculitis |
| **Primary Location** | Posterior lower legs (calves) | Anterior lower legs (shins) |
| **Lesion Onset** | Insidious, evolves serially or in crops | Rapid onset, lesions appear simultaneously |
| **Pain/Tenderness** | Mild to moderate | Exquisitely tender and painful |
| **Ulceration** | **Frequent** | **Never ulcerates** |
| **Healing** | Leaves atrophic scars | Resolves completely without scarring |

*Other differentials include:*
*   **[[Syphilis|Tertiary syphilis]] (syphilitic gumma):** Usually presents as a unilateral, single punched-out ulcer.
*   **[[Polyarteritis nodosa]] (PAN):** A systemic necrotizing vasculitis that can also cause subcutaneous nodules and ulcerations.
*   **Other infectious panniculitides** or **inflammatory panniculitides**.

### Treatment
*   **Eradicate Triggers:** If an underlying tuberculosis infection is identified, a full course of **antitubercular therapy** (ATT) is the treatment of choice and is usually curative.
*   **Supportive Measures:** 
    *   Adequate rest and leg elevation.
    *   Compression therapy if associated with venous stasis.
*   **Medical Therapy:** In idiopathic cases (true nodular vasculitis without TB), treatments may include [[NSAIDs\|nonsteroidal anti-inflammatory drugs]] (NSAIDs), potassium iodide, [[dapsone]], or systemic [[Topical and Systemic Corticosteroids|corticosteroids]] for refractory inflammation.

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
