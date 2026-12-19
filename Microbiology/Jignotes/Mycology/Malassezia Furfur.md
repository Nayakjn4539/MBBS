---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 239
---

# Malassezia Furfur

Malassezia furfur is a lipophilic fungus responsible for various forms of superficial mycoses in humans. It primarily targets the stratum corneum of the skin and is notorious for thriving in moist, humid environments and areas rich in [[sebaceous glands]]. 

#### Clinical Manifestations

**1. [[Tinea Versicolor]] (or [[Pityriasis Versicolor]])**
*   **Characteristics:** Presents as flat-round, scaly patches exhibiting either hypopigmentation or hyperpigmentation of the skin.
*   **Symptoms:** Lesions are typically non-inflammatory and non-pruritic, though they can rarely be itchy.
*   **Common Sites:** Frequently involves areas rich in sebaceous glands such as the neck, chest, and upper arms.
*   **Differential Diagnosis:** Often clinically mistaken for [[vitiligo]]; however, a key differentiating factor is that vitiligo patches are not scaly.

**2. Other Associated Conditions** 
*   **[[Seborrheic dermatitis]]:** Manifests as erythematous, pruritic, and scaly lesions. It is commonly known as dandruff in adults and cradle cap in babies. This condition can be particularly severe in patients with advanced [[AIDS]].
*   **[[Atopic dermatitis]]**.
*   **[[Folliculitis]]:** A localized infection of the hair follicle.
*   **Disseminated infection:** Systemic involvement occurs rarely.

#### Laboratory Diagnosis
The diagnosis of Malassezia furfur infections heavily relies on characteristic clinical presentation coupled with rapid microscopic and physical examinations:

| Diagnostic Method | Finding/Observation |
| :--- | :--- |
| **KOH wet mount** | Treatment of skin scrapings with Potassium Hydroxide reveals a classic **spaghetti and meatballs appearance** representing short, thick fungal hyphae mixed with clusters of yeast cells. |
| **[[Wood's lamp examination]]** | Exposure of the affected skin to UV light yields a characteristic **golden yellow fluorescence**. |

> [!warning] Diagram Alert
> Microscopic view showing the classic "spaghetti and meatballs" appearance of Malassezia furfur on a KOH mount, alongside a clinical photo demonstrating golden yellow fluorescence under a Wood's lamp.

*Mnemonic for presentation and diagnosis:*
**M-A-L-A-S-S-E-Z-I-A**
**M**acules (Hypo/hyperpigmented)
**A**symptomatic (mostly non-pruritic)
**L**ipophilic fungus
**A**rms, chest, and neck (sebaceous areas)
**S**paghetti and meatballs (KOH mount)
**S**eborrheic dermatitis/Scaly lesions
**E**xamine with Wood's lamp (Golden-yellow)
**Z**ero inflammation (usually)
**I**nfections like Tinea versicolor
**A**IDS patients get severe seborrhea

#### Treatment
Treatment strategies depend on the extent and severity of the fungal infection:
*   **Topical Therapy:** [[Clotrimazole]] is applied locally for targeted skin lesions.
*   **Oral Therapy:** Oral [[Fluconazole]] is prescribed for extensive, refractory, or severe cases.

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
