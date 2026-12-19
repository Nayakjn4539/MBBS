---
status: pending
tags: []
subject: Dermatology
topic: Superficial Fungal Infections
up: 125
---

# Pityriasis Versicolor

**Definition and Etiology**
Pityriasis Versicolor (formerly known as Tinea Versicolor) is a common, chronic, and typically asymptomatic superficial fungal infection of the skin. It is caused by yeasts of the genus [[Malassezia Furfur|Malassezia]], which are part of the normal cutaneous flora.

- **Most common pathogen:** _Malassezia globosa_.
- **Other implicated species:** _Malassezia furfur_, _Malassezia sympodialis_, _Malassezia restricta_, _Malassezia obtusa_, and _Malassezia slooffiae_.

**Risk Factors and Triggers**
The commensal yeast becomes pathogenic when it transitions into a dimorphous state, developing septate hyphae. This phase change is encouraged by several factors:

- Hot and humid climate (summer exacerbation).
- Excessive sweating.
- Pregnancy.
- Immunosuppression and administration of systemic [[Topical and Systemic Corticosteroids|corticosteroids]].
- Oily skin.

---

### Pathogenesis of Pigmentary Changes

The defining feature of Pityriasis Versicolor is its ability to alter skin pigmentation. The organism interacts directly with melanocytes and melanosomes, creating varied color presentations.

| Presentation Type          | Underlying Pathogenic Mechanism                                                                                                                                                                                                                                                                  |
| :------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Hypopigmented Macules**  | The fungus produces C9 and C11 dicarboxylic acids, specifically [[azelaic acid]]. This acid competitively inhibits tyrosinase, decreasing melanin synthesis. Additionally, abnormally small and poorly melanized melanosomes are formed and fail to transfer properly to [[keratinocytes]]. |
| **Hyperpigmented Macules** | The fungal infection induces an inflammatory response that stimulates the formation of larger melanosomes.                                                                                                                                                                                       |

---

### Clinical Features

- **Morphology:** Presents as multiple, well-circumscribed, scaly `macules that can coalesce into larger patches. The color is highly variable (versicolor) and can be pink, fawn, brown, or white.
- **Distribution:** Classically involves the upper trunk, chest, back, proximal arms, lower abdomen, neck, and pubis. This specific trunk-heavy pattern is aptly described as fitting a **"lady's bathing suit"** distribution. Facial and scalp lesions are rare but can occur in infants or immunocompromised patients.
- **Symptoms:** Generally asymptomatic, though mild pruritus and inflammation may occur.
- **Clinical Signs:**
  - **Coup d'ongle sign of Besnier (Besnier's sign / Scratch test):** The lesions appear relatively flat, but scraping the surface with a fingernail or glass slide easily provokes fine, branny (furfuraceous scales).

---

### Investigations

**1. [[KOH Mount|Potassium Hydroxide Mount]] (10-20% KOH)**

- The most rapid and reliable diagnostic test.
- **Findings:** Demonstrates short, thick, branched fungal hyphae alongside large numbers of grouped, round spores.
- **Mnemonic:** This characteristic microscopic pattern is famously described as the **"Spaghetti and Meatballs"** appearance.
- _Tip:_ Adding 20-40% dimethyl sulfoxide (DMSO) speeds up the clearing of keratin without needing to heat the slide.

> [!warning] Diagram Alert
> illustration showing the spaghetti and meatball appearance of short hyphae and round spores under a KOH mount

**2. [[Wood's Lamp Examination]]**

- Used to visualize the full extent of the disease, as subclinical lesions become visible.
- **Findings:** The lesions classically fluoresce a yellow-green, apple-green, or coral-yellow color.

**3. Histopathology**

- Rarely needed for diagnosis.
- Shows a thick basket-weave stratum corneum containing hyphae and spores.
- Can be highlighted using stains such as Periodic acid-Schiff (PAS), Gram stain, Parker blue-black ink, or 1% Chicago sky blue 6B.

**4. Culture**

- Rarely performed routinely. _Malassezia_ species require lipid-enriched media (e.g., olive oil overlaid media) at 37°C to grow, forming creamy or yellowish colonies.

---

### Differential Diagnosis

The presentation can occasionally be confused with other pigmentary or papulosquamous disorders. Key differentials include,:

- **[[Pityriasis Alba]]**: Usually lacks the fine scaling of PV, KOH is negative, common in children with atopic dermatitis.
- **[[Seborrheic Dermatitis]]**: Scales are yellow and greasy (not branny); typically favors nasolabial folds, scalp, and eyebrows.
- **[[Pityriasis Rosea]]**: Features a herald patch and follows a "Christmas tree" distribution along Langer's lines.
- **[[Syphilis|Secondary Syphilis]] (Macular syphilid)**: Lesions are often copper-colored, indurated, and involve palms and soles. VDRL/RPR are positive.
- **[[Leprosy|Hansen's Disease]] (Leprosy)**: Hypopigmented macules will have sensory loss, anhidrosis, or thickened nerves.
- **[[Vitiligo]]**: Chalky/milky white macules with total pigment loss; no scaling upon scraping.

---

### Treatment and Management

**1. Topical Therapy (First-line for localized disease)**

- **Antifungals:** Topical imidazole derivatives (e.g., [[miconazole]], [[clotrimazole]], [[ketoconazole]], [[econazole]]) or allylamines (e.g., topical [[terbinafine]]) applied once or twice daily.
- **Selenium sulfide (2.5%)** or ketoconazole 2% shampoo: Applied and left on the skin for 5-10 minutes before washing off.

**2. Systemic Therapy (For extensive, severe, or recalcitrant disease)**

- [[Fluconazole]]: 400 mg single oral dose.
- Ketoconazole: 200 mg daily for three consecutive days.
- [[Itraconazole]]: 200 mg daily for 7 days.

> **Clinical Pearl for Exams:**
> Systemic griseofulvin and systemic (oral) terbinafine are **NOT** effective in the treatment of Pityriasis Versicolor.
> _Mnemonic:_ **G**riseofulvin and oral **T**erbinafine are **G**arbage **T**herapies for Pityriasis Versicolor.

**3. Patient Counseling**

- The fungal infection is cured rapidly, but the hypopigmentation may persist for weeks or months because the re-pigmentation of the melanosomes takes time. Gradual UV exposure can aid in regaining normal skin color.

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
