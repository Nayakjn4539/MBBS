---
status: pending
tags: []
subject: Dermatology
topic: Eczema And Dermatitis
up: 19
---

# Irritant Contact Dermatitis

### Definition
Irritant contact dermatitis (ICD) is an inflammatory skin reaction resulting from direct physical or chemical damage to the skin surface. It is the most common type of [[Acute Eczematous Dermatitis|contact dermatitis]], occurring more frequently than [[allergic contact dermatitis]]. Unlike allergic forms, ICD is non-immunologic and can cause an eruption in almost anyone who comes into contact with the offending substance, provided the concentration and duration of exposure are sufficient.

### Pathophysiology
The underlying mechanism of ICD involves direct, non-immune mediated damage to the [[epidermis]]. 
*   **Barrier Disruption:** The offending agent damages the stratum corneum, leading to the disruption of the epidermal barrier.
*   **Cellular Toxicity:** The agent exerts a direct cytotoxic effect on [[keratinocytes]].
*   **Inflammatory Cascade:** This physical or chemical injury triggers the release of pro-inflammatory cytokines and mediators, leading to localized inflammation without the need for prior immunological sensitization.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of barrier disruption, keratinocyte damage, and cytokine release in Irritant Contact Dermatitis

### Etiology and Common Irritants
ICD is often triggered by cumulative exposure to weak irritants or sudden exposure to strong chemicals. Common culprits include:
*   **Weak/Marginal Irritants:**
    *   Water (prolonged immersion)
    *   Soaps and detergents
    *   Saliva, urine, and feces (common in [[diaper dermatitis]])
*   **Strong Irritants:**
    *   Acids (e.g., sulfuric acid, hydrofluoric acid)
    *   Alkalis (e.g., bleach, wet cement)
    *   Solvents and petroleum products (e.g., gasoline)
*   **Physical Factors:**
    *   Friction, minor repetitive trauma, and fiberglass

### Clinical Features
The clinical presentation of irritant contact dermatitis depends largely on the nature of the irritant, its concentration, and the chronicity of exposure. A hallmark feature of ICD is that the rash is strictly restricted to the site of contact and does not disseminate.

*   **Acute Irritant Contact Dermatitis:** Follows exposure to strong irritants. It progresses rapidly from erythema to [[edema]] and papulovesiculation. In severe cases, such as chemical burns, it can lead to blistering, [[Tissue Necrosis|necrosis]], and frank ulceration. Symptoms are primarily burning, stinging, or pain.
*   **Chronic (Cumulative) Irritant Contact Dermatitis:** Follows repeated, prolonged exposure to weak irritants (e.g., frequent hand washing). It manifests as dry, scaly, erythematous, and lichenified plaques. Fissuring is common, and pruritus (itching) may become more prominent in chronic stages.
*   **Common Sites:** The hands are the most frequently affected site, especially in the context of occupational hand eczema. 

### Diagnosis
The diagnosis is predominantly clinical, relying on a meticulous history and physical examination. 
*   **History:** Focus on occupational exposures, household chores, hobbies, and the use of personal care products. 
*   **Patch testing:** Primarily utilized to rule out allergic contact dermatitis. In pure ICD, the patch test will be negative. Care must be taken not to use overly high concentrations of test allergens, as they can cause false-positive primary irritant reactions. 

### Differential Diagnosis: Irritant vs. Allergic Contact Dermatitis
Differentiating between the two main types of contact dermatitis is crucial for appropriate management. 

| Feature | Irritant Contact Dermatitis | Allergic Contact Dermatitis |
| :--- | :--- | :--- |
| **Pathogenesis** | Direct toxic damage (Non-immune) | [[Type IV hypersensitivity reaction]] (Immune) |
| **Prior Sensitization** | Not required; occurs on first adequate exposure | Required; occurs only in sensitized individuals |
| **Susceptibility** | All exposed people | Only genetically predisposed/sensitized individuals |
| **Distribution of Lesions** | Strictly restricted to the site of contact | May spread or disseminate beyond the site of contact |
| **Primary Symptom** | Burning, stinging, or pain | Pruritus (Itching) |
| **Patch Testing** | Negative | Positive for a specific allergen |

> **Mnemonic for Irritant Contact Dermatitis:** **"BURN"**
> *   **B** - **B**arrier disruption (non-immune mechanism)
> *   **U** - **U**niversal (can happen to anyone exposed to the irritant)
> *   **R** - **R**estricted strictly to the site of contact
> *   **N** - **N**egative patch test

### Management
The primary goal in treating ICD is to restore the integrity of the epidermal barrier and reduce inflammation.

1.  **Avoidance and Protection:** 
    *   Identify and completely avoid the offending irritant.
    *   Use appropriate personal protective equipment (PPE), such as protective [[gloves]], particularly in occupational settings.
2.  **Barrier Restoration:** 
    *   Frequent and liberal use of [[emollients]] and barrier creams (e.g., white petrolatum) to seal moisture and protect the skin from further damage.
3.  **Pharmacotherapy:**
    *   **Corticosteroids:** Used to rapidly decrease inflammation. Low to medium potency is preferred for thin skin, while higher potency may be needed for thickened areas. Ointment bases are generally more effective than creams for chronic, lichenified, and dry lesions.
    *   **Topical Calcineurin Inhibitors:** Agents like [[tacrolimus]] can be used as steroid-sparing alternatives, especially on sensitive areas like the face or eyelids.
    *   **Systemic Therapy:** In severe, generalized, or highly recalcitrant cases, short courses of systemic corticosteroids may be indicated.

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
