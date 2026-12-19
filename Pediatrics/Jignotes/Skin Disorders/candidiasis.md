---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 540
---

# candidiasis

### Etiology and Pathogenesis
Candidiasis is a superficial mucocutaneous fungal infection primarily caused by **[[Candida albicans]]**, which is a normal commensal organism of the human body. It becomes pathogenic when the host's normal flora or immune defenses are disrupted. Less frequently, other species such as **Candida glabrata** may be involved.

#### Predisposing Factors
The transition from a commensal yeast to a pathogenic infection is often triggered by specific local or systemic risk factors. 

**Mnemonic to remember Predisposing Factors:** **C-A-N-D-I-D-A**
*   **C** - **Corticosteroid therapy** (both systemic and topical/inhaled)
*   **A** - **Antibiotic therapy** (prolonged use alters normal bacterial flora)
*   **N** - **Neonatal period** (contracted during birth in the birth canal or early infancy)
*   **D** - **[[Diabetes mellitus]]** or other endocrine disorders
*   **I** - **[[Immunization during illness#Immunocompromised States|Immunocompromised states]]** (e.g., **[[HIV  AIDS|HIV infection]]**, **[[leukemia]]**, malnutrition)
*   **D** - **Dampness** (obesity, excessive sweating, or moisture in skin folds)
*   **A** - **Altered oral hygiene** (e.g., poor dental care, **[[xerostomia]]**)

### Clinical Manifestations
The clinical presentation of candidiasis varies significantly depending on the affected anatomical site. 

> [!warning] Diagram Alert
> clinical photographs showing oral thrush with white curd-like patches on the tongue, and candidal diaper dermatitis demonstrating beefy red erythema with characteristic satellite pustules involving the flexural folds

| Clinical Type | Clinical Features and Distribution |
| :--- | :--- |
| **[[Candidiasis-Oral\|Oral Candidiasis]]** (Thrush) | Presents as soft, creamy white to yellow, elevated plaques or "milk curds". Lesions are easily wiped off to reveal an erythematous, eroded, or bleeding base. Commonly seen on the **buccal mucosa**, **[[tongue]]**, **palate**, and **gingiva**. |
| **Candidal Intertrigo** | Occurs in major skin folds (**axillae**, **groins**, **neck**, perineum). Manifests as erythematous, moist, macerated lesions with a frayed, irregular edge. Characterized by the presence of **satellite pustules** at the periphery. |
| **Candidal Diaper Dermatitis** | Seen in infants as well-defined weeping or eroded lesions with a scalloped border and **satellite pustules**. Crucially, it involves the **flexures** (depth of the skin folds), which differentiates it from simple **irritant diaper dermatitis** (which typically spares the folds). |
| **Candidal Vulvovaginitis** | Presents with itching, redness, and a thick, white vaginal discharge. |
| **Paronychia** | Candidal infection occurring around the nails, causing erythema, swelling, and pain of the nail fold. |

### Diagnosis
The diagnosis of candidiasis is primarily clinical, based on the characteristic appearance of the lesions (e.g., white plaques that scrape off, satellite pustules in folds). 
*   **Microscopy:** If diagnostic doubt exists, skin scrapings or swabs from the ruptured vesicles/plaques can be examined to visualize fungal elements. 

### Management and Treatment
Treatment principles revolve around eliminating the predisposing factors and administering appropriate antifungal agents. 

#### 1. General Measures
*   Address underlying **predisposing factors** (e.g., control blood sugar in diabetes, optimize weight in obesity).
*   Keep affected areas (especially skin folds and the diaper area) clean and dry.
*   For diaper dermatitis, change diapers frequently, avoid semi-absorbent occlusive disposable diapers, and leave the area open to air when possible. 

#### 2. Topical Therapy (First-Line)
*   **Skin Folds and Diaper Area:** 
    *   **Imidazole creams** (**[[clotrimazole]]**, **[[miconazole]]**, or **[[ketoconazole]]**) applied locally.
    *   **Nystatin cream** is highly effective for skin folds.
    *   A mild **topical corticosteroid** combined with an antifungal agent may be used initially to reduce severe acute inflammation.
    *   **Gentian violet** (0.25% to 0.5% paint) can be applied twice daily for skin pustules or umbilical infections in young infants.
*   **Oral Mucosa:**
    *   **Nystatin suspension/lotion** or **miconazole oral gel** applied topically to the oral lesions. For young children, caregivers can apply the solution directly with a clean cotton swab.
    *   **Clotrimazole troches** or mouth paint can also be used.
*   **Vulvovaginitis:**
    *   **Clotrimazole** or **miconazole pessaries/creams** for 3 to 7 days.

#### 3. Systemic Therapy (Refractory or Severe Disease)
Systemic treatment is reserved for widespread disease, immunocompromised patients (e.g., **HIV infection**), or cases unresponsive to topical therapies.
*   **[[Fluconazole]]**: Given orally as a single dose (for uncomplicated conditions) or continued weekly for extensive disease.
*   **[[Itraconazole]]**: Used as an alternative systemic oral therapy. 
*   In severe, disseminated infections in immunocompromised children, systemic or intravenous antifungal agents may be required.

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
