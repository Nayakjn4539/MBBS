---
status: pending
tags: []
subject: Dermatology
topic: Superficial Fungal Infections
up: 123
---

# Tinea Manuum

Tinea manuum is a superficial fungal infection (dermatophytosis) that specifically affects the hands. It is characterized by the invasion of the keratinized layers of the skin by dermatophytes. 

#### Etiology and Pathogenesis
The most common causative organism for tinea manuum is **Trichophyton rubrum**. The fungus thrives in the dead [[Keratinocytes|keratin]] of the stratum corneum. 

*   **Transmission:** It frequently occurs in conjunction with other dermatophyte infections, most notably [[tinea pedis]] (fungal infection of the feet). Autoinoculation from scratching infected feet is a common route of transmission. 

#### Clinical Features
The clinical presentation of tinea manuum is often distinctive, though it can mimic other eczematous conditions. 

*   **Morphology:** The infection typically presents as dry, scaly, and erythematous patches on the palmar surface. 
*   **Hyperkeratosis:** Diffuse thickening of the palmar skin is a hallmark sign. 
*   **Distribution:** A classic and highly suggestive clinical pattern is the simultaneous involvement of **both feet and only one hand**. 

> **Mnemonic for Classic Distribution:** 
> Remember the **"Two-to-One Rule"** (2 feet : 1 hand). If a patient presents with a scaly right hand and two scaly feet, always suspect tinea manuum combined with tinea pedis. 

> [!warning] Diagram Alert
> illustration demonstrating the classic two feet and one hand distribution pattern of scaly hyperkeratotic plaques in a patient with tinea manuum and tinea pedis

#### Diagnosis
The diagnosis relies on clinical suspicion combined with simple bedside and laboratory testing.

| Diagnostic Modality | Findings |
| :--- | :--- |
| **Clinical Examination** | Dry, scaly, erythematous patches, often unilateral on the hand with bilateral foot involvement. |
| **Potassium hydroxide (KOH) mount** | Scrapings taken from the active scaly edge are treated with 10-20% [[KOH Mount\|potassium hydroxide]] to dissolve the keratin. Microscopic examination reveals **refractile branching hyphae**. |
| **Fungal Culture** | Growth on Sabouraud dextrose agar can identify the specific dermatophyte species (e.g., *Trichophyton rubrum*). |

#### Treatment and Management
The management of tinea manuum follows the same therapeutic principles as the treatment for tinea pedis. Because palmar skin is thick, systemic therapy is often required to achieve complete clearance, especially if [[Onychomycosis|tinea unguium]] (nail involvement) is present.

**1. General Measures:**
*   Keep the hands dry and avoid excessive occlusion. 
*   Treat coexisting fungal infections (like tinea pedis or [[tinea cruris]]) simultaneously to prevent autoinoculation.

**2. Topical Antifungal Therapy:**
Suitable for mild or early cases. Agents should be applied to the affected area regularly. 
*   **Azole derivatives:** [[Miconazole]] 2% gel/cream, [[Clotrimazole]] 1% cream, or Econazole nitrate. 
*   **Allylamine derivatives:** [[Terbinafine]] cream or [[Tolnaftate]] 10 mg/mL solution.
*   **Others:** [[Ciclopirox olamine]]. 

**3. Systemic Antifungal Therapy:**
Systemic medications are indicated for extensive, chronic, or refractory cases of tinea manuum, or when topical therapies fail. 
*   **Griseofulvin:** Administered as ultramicrosize griseofulvin for a requisite period (often 4 to 6 weeks). It is best absorbed with a fatty meal. 
*   **Alternative Systemic Agents:** [[Ketoconazole]] (200 mg daily) or other modern systemic antifungals like oral terbinafine or [[itraconazole]] may be used depending on the clinical scenario.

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
