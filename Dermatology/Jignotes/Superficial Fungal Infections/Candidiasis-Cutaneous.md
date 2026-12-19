---
status: pending
tags: []
subject: Dermatology
topic: Superficial Fungal Infections
up: 127
---

# Candidiasis-Cutaneous

### Cutaneous Candidiasis

**[[Candidiasis-Cutaneous#Cutaneous Candidiasis|Cutaneous candidiasis]]** is a common opportunistic superficial fungal infection primarily caused by the yeast **[[Candida albicans]]**. While *Candida albicans* is a normal commensal in the **oral mucosa**, **[[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]**, and **vaginal mucosa**, it can transition into a pathogenic state under favorable conditions, producing both yeast and filamentous forms (**pseudohyphae**).

#### Etiology and Risk Factors
The infection is caused by *Candida albicans* and occasionally non-albicans species like *Candida tropicalis* or *Candida krusei*. A healthy immune system and normal skin barrier usually prevent overgrowth.

**Mnemonic for Predisposing Factors: "MODA-PICS"**
*   **M**oisture / Maceration (prolonged water immersion, excessive sweating)
*   **O**besity (creates deep, moist skin folds that encourage fungal growth)
*   **D**iabetes mellitus (and other endocrinopathies)
*   **A**ntibiotics (use of **broad-spectrum antibiotics** alters normal skin/mucosal flora)
*   **P**regnancy
*   **I**mmunosuppression (e.g., **[[HIV  AIDS|HIV infection]]**, extremes of age)
*   **C**ontraceptives (use of oral contraceptive pills)
*   **S**teroids (systemic or topical **[[Topical and Systemic Corticosteroids|corticosteroids]]**)

#### Clinical Variants

**1. Candidal intertrigo**
*   Affects the **intertriginous areas** (skin folds) such as the axillae, groins, inframammary folds, and interdigital web spaces.
*   Presents as bright red, macerated, oozing plaques with scalloped/frayed borders.
*   **Hallmark finding:** The presence of discrete **satellite pustules** and papules at the periphery of the main plaque.
*   Accompanied by severe itching and burning.

> [!warning] Diagram Alert
> Illustration of candidal intertrigo showing a central bright red, macerated plaque in a skin fold, prominently surrounded by discrete satellite pustules at the advancing edges

**2. Candidal paronychia**
*   Inflammation of the **proximal nail fold**, frequently seen in individuals exposed to chronic wet work (e.g., cooks, bakers, housewives) and diabetic patients.
*   Presents as a red, swollen nail fold with the loss of the cuticle. The nail fold detaches from the **nail plate**.
*   A small bead of pus can often be expressed.
*   Chronic infection leads to secondary nail dystrophy, rendering the nail plate yellow-brown and ridged.

**3. Napkin candidiasis (Diaper Dermatitis)**
*   Common in infants due to the moist, occlusive environment of diapers.
*   Presents as a fiery red rash in the perineum and buttocks.
*   Characterized by pustules studding the fringed borders and classic **satellite lesions** extending beyond the primary diaper contact area.

**4. Mucosal Candidiasis**
*   **[[Candidiasis-Oral|Oral candidiasis]]** (Thrush): Grayish-white, "curdy" pseudomembranous plaques on the **buccal mucosa**, **[[tongue]]**, and **palate**. Scraping the plaque reveals a raw, bleeding, erythematous base.
*   **Angular cheilitis** (Perlèche): Painful fissuring, erythema, and crusting at the angles of the mouth.
*   **Median rhomboid glossitis**: A central, diamond-shaped, depapillated red area on the dorsum of the tongue.

**5. Genital Candidiasis**
*   **Candidal vulvovaginitis**: Presents with intense pruritus, edema, and a characteristic thick, white, curdy **vaginal discharge**.
*   **Candidal balanoposthitis**: Itchy, erythematous, scaly papules and erosions on the **glans penis** and prepuce. Common in uncircumcised males or partners of females with vaginal candidiasis.

**6. Chronic mucocutaneous candidiasis**
*   A rare, persistent condition associated with underlying endocrine dysfunction (e.g., **autoimmune polyendocrinopathy candidiasis ectodermal dystrophy**) or immune defects (e.g., **STAT1 mutation**, **IL-17 deficiency**).
*   Manifests as severe, recurrent, hyperkeratotic, horn-like, or granulomatous plaques on the skin, nails, and mucous membranes.

#### Diagnosis & Investigations

| Investigation | Findings / Utility |
| :--- | :--- |
| **[[KOH Mount\|Potassium hydroxide mount]]** (10-20% KOH) | Best initial bedside test. Dissolves keratin to reveal budding **yeast cells** and elongated **pseudohyphae**. |
| **Gram Stain** | Shows densely staining Gram-positive ovoid bodies. |
| **Sabouraud dextrose agar** (SDA) | Culture medium of choice. Yields creamy, grayish, moist colonies in about 4 days. |
| **Germ tube test** (Reynold-Braude phenomenon) | Rapid identification method. *Candida albicans* forms germ tubes within 2 hours when incubated in human serum at 37°C. |
| **Chrom agar** | Used to differentiate non-albicans species based on specific colony colors. |

#### Management

**General and Preventive Measures**
*   Address underlying predisposing factors: Optimize glycemic control in **[[diabetes mellitus]]**, encourage weight reduction.
*   Keep **intertriginous areas** dry and well-ventilated.
*   Avoid prolonged exposure to wet work; use protective, cotton-lined gloves for hand protection.
*   Discontinue offending medications (e.g., broad-spectrum antibiotics) if clinically feasible.

**Pharmacological Treatment**

| Modality | Indications | Preferred Agents & Dosages |
| :--- | :--- | :--- |
| **Topical Antifungals** | Uncomplicated cutaneous candidiasis, localized intertrigo, balanoposthitis | **Azole derivatives**: **[[Miconazole]]** 2%, **[[Clotrimazole]]** 1%, **[[Ketoconazole]]** 2% cream applied twice daily.<br>Other options: **[[Nystatin]]**, **[[Ciclopirox olamine]]**. |
| **Systemic Antifungals** | Recurrent infections, extensive skin involvement, immunocompromised hosts, severe vulvovaginitis | **[[Fluconazole]]**: 150 mg single dose (vaginal), 150 mg weekly (recurrent), or 50-100 mg/day (cutaneous).<br>**[[Itraconazole]]**: 100-200 mg/day.<br>*Note: Oral* ***[[terbinafine]]*** *is ineffective for Candida infections.* |
| **Special Regions** | Oral Thrush | **Clotrimazole** troches, **Nystatin oral suspension**, or systemic **Fluconazole** in refractory/HIV cases. |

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
