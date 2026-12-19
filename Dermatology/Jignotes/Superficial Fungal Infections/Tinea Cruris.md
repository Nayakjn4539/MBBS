---
status: pending
tags: []
subject: Dermatology
topic: Superficial Fungal Infections
up: 121
---

# Tinea Cruris

Tinea cruris is a highly pruritic, superficial fungal infection of the glabrous skin of the groin and inner thighs. It is colloquially known as "jock itch" or "dhobi itch". This condition falls under the broader category of dermatophytosis (ringworm infections), which specifically target keratinized tissue.

### Etiology and Pathogenesis
The causative organisms are dermatophytes, which are keratinophilic fungi that invade the stratum corneum. The infection is typically driven by three primary species:
1. **Trichophyton rubrum**: The most common and often the most resistant to treatment.
2. **Epidermophyton floccosum**.
3. **Trichophyton mentagrophytes** (specifically *var. interdigitale*).

*Mnemonic to remember the common organisms for Tinea Cruris:*
**MET** your match in the groin!
**M** - *Trichophyton Mentagrophytes*
**E** - *Epidermophyton floccosum*
**T** - *Trichophyton rubrum*

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of dermatophyte infection from adhesion to the stratum corneum, invasion into keratinized tissue, and the subsequent generation of a host immune response leading to classic annular lesions

### Clinical Features
The clinical presentation of tinea cruris is highly characteristic and usually allows for a straightforward diagnosis. 

*   **Morphology**: Begins as an erythematous papule or vesicular patch that spreads peripherally and partly clears in the center, producing a classic annular plaque or arcuate polycyclic lesion.
*   **Active Margin**: The border is sharply defined, raised, scaly, and frequently studded with papules, vesicles, or pustules.
*   **Distribution**: Lesions characteristically involve the inguinal folds and extend downward onto the medial thighs and backward to the [[perineum]] or perianal area. 
*   **Symmetry**: It is usually bilateral but asymmetrical.
*   **Symptoms**: It is accompanied by intense pruritus (itching).
*   **Key Clinical Pearl**: The scrotum is rarely involved in tinea cruris, which is a crucial differentiating factor from candidal intertrigo. 

### Atypical Presentation: Tinea Incognito
If a patient inappropriately applies a topical corticosteroid to the area, the classical features of the infection are masked, a condition known as tinea incognito.
*   The characteristic annular border and central clearing are lost.
*   Pruritus and erythema may be reduced initially.
*   Presents with diffuse scaling and may develop deep nodules or [[folliculitis]].

### Differential Diagnosis

| Disease | Distinguishing Features |
| :--- | :--- |
| **Candidal Intertrigo** | Deeply erythematous, macerated plaques with frayed edges. Hallmark presence of **satellite pustules**. Frequently involves the scrotum. |
| **Erythrasma** | Caused by *Corynebacterium minutissimum*. Asymptomatic reddish-brown macules. Shows brilliant **coral-red fluorescence** under Wood's lamp. |
| **[[Psoriasis\|Inverse Psoriasis]]** | Well-demarcated, shiny, deep red plaques located in the flexures. Lacks scaling and central clearing. Auspitz sign may be positive elsewhere. |
| **[[Seborrheic Dermatitis]]** | Erythematous patches with greasy, yellow scales. Usually accompanied by lesions on the scalp, face, and chest. |

### Investigations
While the diagnosis is often clinical, laboratory confirmation is recommended, especially for atypical, extensive, or treatment-resistant cases.

*   **[[KOH Mount|Potassium Hydroxide Mount]] (KOH)**: The most simple, inexpensive, and sensitive test. Scrapings must be taken from the active, scaly edge of the lesion. A 10% to 20% KOH solution dissolves the keratin, revealing refractile, branching septate hyphae under the microscope. 
*   **Fungal Culture**: Scrapings are inoculated onto Sabouraud dextrose agar (SDA) or dermatophyte test medium (DTM). Growth typically appears within 1 to 2 weeks and is used to identify the exact species.
*   **[[Wood's Lamp Examination]]**: Dermatophytes causing tinea cruris generally do not fluoresce. This tool is mainly used to rule out erythrasma (coral-pink fluorescence).

> [!warning] Diagram Alert
> microscopic view drawing of a positive KOH mount demonstrating elongated, branching, septate fungal hyphae among epithelial squamous cells

### Treatment and Management

#### General Measures
*   Maintain strict personal hygiene. Keep the groin dry and cool.
*   Wear loose-fitting, cotton underwear to reduce friction and moisture.
*   Avoid sharing towels or clothing.
*   Treat coexisting [[tinea pedis]] (athlete's foot) to prevent autoinoculation, which is a common source of recurrent groin infections.

#### Pharmacological Therapy
Topical agents are the first-line treatment for localized, uncomplicated tinea cruris. Systemic oral agents are reserved for extensive, inflammatory, or highly recalcitrant cases.

**1. Topical Antifungals**
Applied 1 to 2 times daily, extending at least 2 cm beyond the active border.
*   **[[Allylamines]]**: e.g., [[Terbinafine]] 1% cream, [[Butenafine]] 1% cream. These are **fungicidal** (inhibit squalene epoxidase) and typically require a shorter treatment duration of 1 to 2 weeks.
*   **Azole derivatives**: e.g., [[Clotrimazole]] 1%, [[Miconazole]] 2%, [[Ketoconazole]] 2%, [[Econazole]] 1%, Luliconazole. These are **fungistatic** (inhibit 14α-demethylase, reducing [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]] synthesis) and usually require 2 to 4 weeks of twice-daily application.
*   **Other agents**: [[Ciclopirox olamine]] 1% cream is also highly effective.

**2. Systemic Antifungals**
Indicated for widespread disease or when fungal folliculitis is present.
*   **Terbinafine**: 250 mg orally once daily for 1 to 2 weeks.
*   **[[Itraconazole]]**: 100 to 200 mg orally daily for 1 to 2 weeks.
*   **[[Fluconazole]]**: 150 mg orally once weekly for 2 to 4 weeks.
*   **Griseofulvin**: Ultramicrosize form 500 mg orally daily (or 10-20 mg/kg/day in children) for 2 to 4 weeks. Must be taken with a fatty meal for optimal absorption.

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
