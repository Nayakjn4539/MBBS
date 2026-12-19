---
status: pending
tags: []
subject: Dermatology
topic: Superficial Fungal Infections
up: 120
---

# Tinea Corporis

### Tinea Corporis (Ringworm of the Body)

**Definition and Etiology**
Tinea corporis, frequently referred to as tinea circinata or simply ringworm, is a superficial fungal infection that primarily affects the glabrous skin (non-hairy skin). It specifically excludes dermatophyte infections of the scalp ([[tinea capitis]]), beard (tinea barbae), face (tinea faciei), hands ([[tinea manuum]]), feet ([[tinea pedis]]), and groin ([[tinea cruris]]).
*   **Pathogens:** It is primarily caused by species of *[[Trichophyton]]* (especially *Trichophyton rubrum* and *Trichophyton mentagrophytes*), *[[Microsporum]]*, and *[[Epidermophyton]]*. 

### Clinical Features
The morphology and distribution of tinea corporis are highly characteristic:
*   **Classic Morphology:** Lesions begin as circular, sharply circumscribed, dry, scaly, and slightly erythematous or hypopigmented patches. 
*   **Active Margin:** An **advancing scaling edge** is a prominent clinical hallmark, often studded with small papules or vesicles.
*   **Central Clearing:** As the active margin expands centrifugally, progressive central clearing creates the classic **annular plaque** or "ringworm" appearance. 
*   **Configuration:** Lesions can merge to form intricate concentric circles or polycyclic patterns.
*   **Symptoms:** Intense pruritus (itching) is nearly always present.

> [!warning] Diagram Alert
> clinical photograph or illustration of an annular plaque on the trunk showing a prominent raised, scaly erythematous border and clear center

### Clinical Variants and Special Scenarios
*   **Tinea Incognito:** An atypical clinical presentation resulting from the inappropriate application of a topical corticosteroid or a calcineurin inhibitor. This suppresses the local immune response, leading to altered morphology (loss of the active scaly border, widespread diffuse scaling, and reduced itching) making it difficult to recognize clinically.
*   **Extensive/Widespread Infection:** Rapidly spreading or unusually widespread tinea corporis should prompt an evaluation for underlying [[immunosuppression]], serving as a potential presenting sign of [[acquired immunodeficiency syndrome]] (AIDS).

### Differential Diagnosis
The clinical appearance of tinea corporis can closely mimic several other papulosquamous disorders and inflammatory dermatoses. 

| Disease | Key Differentiating Features |
| :--- | :--- |
| **[[Psoriasis]]** | Presents with well-demarcated thick plaques and silvery-white micaceous scales. Positive [[Psoriasis\|Auspitz sign]] (pinpoint bleeding upon scraping) and often involves pressure points (elbows, knees). |
| **[[Pityriasis Rosea]]** | Begins with a single primary herald patch, followed days later by a secondary eruption of smaller scaly oval macules distributed along the skin cleavage lines (Christmas tree pattern). |
| **[[Nummular Eczema]]** | Intensely itchy, coin-shaped (nummular) vesicular and crusted plaques. It lacks the prominent central clearing seen in tinea corporis. |
| **[[Syphilis\|Secondary Syphilis]]** | Scaly, coppery-red maculopapular rash that characteristically involves the palms and soles. Often accompanied by generalized lymphadenopathy. |
| **[[Granuloma Annulare]]** | Annular plaques with a smooth, firm, non-scaly, elevated border. Completely lacks the surface epidermal scaling typical of dermatophytosis. |

### Investigations
*   **[[KOH Mount|Potassium Hydroxide Mount]] (10-20% KOH):** The simplest and most sensitive bedside test. Skin scrapings are taken with a blunt scalpel blade precisely from the active advancing border. A drop of KOH is applied to dissolve the [[Keratinocytes|keratin]], revealing characteristic **refractile branching septate hyphae**. The addition of dimethyl sulfoxide (DMSO) can accelerate the clearing of the keratin debris without requiring heat.
*   **Fungal Culture:** Material can be cultured on Sabouraud dextrose agar or dermatophyte test medium (DTM) to definitively identify the exact fungal species. DTM contains an indicator that turns red in the presence of alkali-producing dermatophytes.

> [!warning] Diagram Alert
> microscopic view under high power showing translucent, branching, septate fungal hyphae overlapping squamous epithelial cells in a KOH preparation

### Treatment 
Therapy is dictated by the extent of the disease and the presence of any follicular involvement.

#### Topical Therapy
Indicated for **localized disease** lacking fungal folliculitis. Treatment duration is typically 2 to 4 weeks with twice-daily application.
*   **[[Imidazoles]]:** [[Clotrimazole]], [[miconazole]], [[ketoconazole]], [[econazole]], sulconazole, [[oxiconazole]].
*   **[[Allylamines]]:** [[Terbinafine]], naftifine, [[butenafine]]. Note: Terbinafine is highly fungicidal and often only requires a 1-week treatment course.
*   *Caution:* Combination products containing a high-potency corticosteroid (e.g., clotrimazole/betamethasone) should be avoided to prevent the development of tinea incognito and fungal folliculitis.

#### Systemic Therapy
Indicated for **extensive disease**, infections failing topical therapy, or when fungal folliculitis is present.
*   **Terbinafine:** 250 mg orally once daily for 1 to 2 weeks.
*   **[[Itraconazole]]:** 100 mg twice daily or 200 mg daily for 1 week.
*   **[[Fluconazole]]:** 150 mg to 300 mg orally once weekly for 4 weeks.
*   **Griseofulvin:** Ultramicronized form 500-1000 mg/day for 4-6 weeks (must be taken with a fatty meal like milk or ice cream to enhance absorption).

### Mnemonic
To quickly recall the essentials of Tinea Corporis, remember **R-I-N-G-S**:
*   **R** - **R**ing-shaped (annular) plaques with central clearing
*   **I** - **I**tchy (highly pruritic) and involves glabrous skin 
*   **N** - **N**o topical steroids! (Avoid them to prevent Tinea Incognito)
*   **G** - **G**et a KOH mount from the active scaly border (shows branching hyphae)
*   **S** - **S**ystemic antifungals (Terbinafine/Itraconazole) needed for extensive disease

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
