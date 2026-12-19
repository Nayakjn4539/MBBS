---
status: pending
tags: []
subject: Dermatology
topic: Eczema And Dermatitis
up: 20
---

# Nummular Eczema

# Nummular (Discoid) Eczema

### Overview and Definition
Nummular eczema, also widely known as discoid eczema, is a distinct morphologic variant of [[Acute Eczematous Dermatitis|eczema]] characterized by discrete, coin-shaped, erythematous, edematous, vesicular, and crusted patches. The term "nummular" directly translates to "coin-shaped." 

> [!warning] Diagram Alert
> visual representation showing discrete coin shaped erythematous and crusted plaques on the extensor surface of the lower leg or arm typical of nummular eczema

### Epidemiology
*   **Age and Gender Distribution:** In younger adults, females predominate, whereas most patients older than 40 years are male.
*   **Associated Factors:** Alcohol consumption has been strongly associated with the development of nummular eczema in adult males.

### Etiopathogenesis
The exact cause remains elusive, but several triggers and associations are frequently observed:
*   **Microbial Colonization:** The lesions are frequently colonized with *[[Staphylococcus aureus]]* at a frequency similar to that seen in [[atopic dermatitis]].
*   **Contact Allergy:** Relevant positive patch tests are found in one-quarter to one-third of patients. This may represent the primary cause of the dermatitis or a secondary contact allergy that developed from products used to treat the lesions. 
*   **Conditioned Hyperirritability:** New lesions may form secondary to local cutaneous trauma.

### Clinical Features
*   **Initial Presentation:** A single herald lesion or plaque often precedes the generalized eruption and may be present for some time before other lesions appear. 
*   **Morphology:** Primary lesions are well-demarcated, coin-shaped, erythematous, edematous, vesicular, and crusted patches/plaques. Both the center and the periphery of the discoid plaque are active.
*   **Size:** Most lesions are 2 to 4 cm in diameter.
*   **Evolution:** As new lesions appear, the older lesions expand via tiny papulovesicular satellite lesions appearing at the periphery, which subsequently fuse with the main plaque. In severe cases, the condition may spread into palm-sized or larger patches.
*   **Distribution:** Usually begins on the lower legs, dorsa of the hands, or extensor surfaces of the arms. 
*   **Symptomatology:** Pruritus is characteristically severe, paroxysmal, and compulsive. It typically shares the same nocturnal timing seen in atopic dermatitis and prurigo nodularis.

### Histopathology
*   Histologically, nummular eczema is characterized by an acute or subacute spongiotic dermatitis. 

### Differential Diagnosis

| Feature | Nummular Eczema | [[Tinea Corporis]] (Ringworm) | [[Psoriasis]] |
| :--- | :--- | :--- | :--- |
| **Morphology** | Coin-shaped (discoid) with active center and periphery | Annular (ring-like) with central clearing and active margin | Well-defined plaques with silvery scale |
| **Surface** | Vesicular, exudative, crusted | Scaly, papulovesicular margin | Dry, micaceous, silvery scales |
| **Pruritus** | Severe, paroxysmal, nocturnal | Mild to moderate | Variable (moderate) |
| **Diagnosis** | Clinical; biopsy shows spongiotic dermatitis | [[KOH Mount\|Potassium hydroxide mount]] positive for fungal hyphae | Clinical; [[Psoriasis\|Auspitz sign]] positive |

*Note: In adolescents, atopic dermatitis frequently has nummular morphology, but these lesions tend to be more chronic and lichenified.*

### Treatment and Management

**1. General Measures & Skin Care**
*   **Bathing & Emollients:** Initial treatment consists of simple soaking and greasing with an occlusive ointment. 
*   **Trigger Avoidance:** Stopping alcohol consumption may significantly improve clinical response in adult males.

**2. Topical Therapies**
*   **Corticosteroids:** Once-daily or twice-daily application of a potent or superpotent topical corticosteroid cream or ointment is standard. Ointment vehicles are generally more effective, and occlusive therapy may be necessary for stubborn plaques.
*   **Topical Tar:** For refractory plaques, the addition of topical tar as 2% crude coal tar or 20% liquor carbonis detergens (LCD) may be beneficial.

**3. Antimicrobial Therapy**
*   **Systemic Antibiotics:** If secondary staphylococcal infection is present, an oral antibiotic with appropriate coverage (e.g., targeting *Staphylococcus aureus*) should be prescribed.

**4. Symptomatic Control**
*   **Antipruritics:** A sedating antihistamine, [[doxepin]], or [[gabapentin]] administered at bedtime can help with sleep and reduce nocturnal scratching.

**5. Systemic and Refractory Interventions**
*   **Systemic Steroids:** In severe cases refractory to topical agents, intralesional corticosteroid therapy or systemic corticosteroid therapy may be required.
*   **[[Phototherapy]]:** In patients unresponsive to topical steroids, phototherapy with narrow-band UVB (NB-UVB), bath PUVA, or oral PUVA can be highly effective.

### High-Yield Mnemonic
To remember the key features of Nummular Eczema, remember the word **COIN**:
*   **C** - **Coin-shaped** plaques (2-4 cm)
*   **O** - **Oozing**, vesicular, and crusted surfaces
*   **I** - **Intense itch** (nocturnal, paroxysmal) & **Infection** (*S. aureus* colonization)
*   **N** - **Non-sparing** of the center (unlike tinea corporis)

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
