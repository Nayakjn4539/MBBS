---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1067
---

# Clotrimazole

Clotrimazole is a broad-spectrum antifungal agent belonging to the imidazole subclass of azole antifungals. Due to its pharmacokinetic profile and potential for systemic toxicity, it is formulated exclusively for topical and mucosal administration. 

#### **Mechanism of Action**
Like other azole derivatives, clotrimazole exerts its antifungal effects by targeting the fungal cell membrane.
*   It interferes with the biosynthesis of [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]], which is the primary sterol found in the cell membranes of fungi (analogous to cholesterol in mammalian cells).
*   This disruption increases membrane permeability, leading to the leakage of essential intracellular components, toxic accumulation of precursors, and ultimately fungal cell death.

> [!warning] Diagram Alert
> flowchart showing the inhibition of ergosterol synthesis by azole antifungals at the fungal cell membrane

#### **Clinical Indications**
Clotrimazole has a wide range of activity against [[Epidermophyton]], [[Microsporum]], [[Trichophyton]], [[Candida Albicans|Candida]], and [[Malassezia Furfur|Malassezia]] species. It is a drug of choice for various superficial and cutaneous mycoses.

*   **Oropharyngeal candidiasis (Oral thrush):** Highly effective when administered as a troche (lozenge) that dissolves slowly in the mouth.
*   **Vulvovaginal candidiasis:** Routinely treated with topical creams or vaginal inserts. A standard regimen includes a 100 mg vaginal pessary used daily for 6–12 days.
*   **[[Candidiasis-Cutaneous#Cutaneous Candidiasis|Cutaneous candidiasis]]:** Applied directly to affected skin folds or mucosal surfaces.
*   **Dermatophyte infections:** 
    *   [[Tinea pedis]] (Athlete's foot)
    *   [[Tinea cruris]] (Jock itch)
    *   [[Tinea corporis]] (Ringworm of the body)

#### **Pharmacokinetics & Administration**
*   **Route:** Restricted to local application (creams, lotions, vaginal pessaries, and oral troches). 
*   **Absorption:** Systemic absorption following topical application to the skin or vaginal mucosa is negligible, which prevents the severe systemic toxicities (e.g., severe liver injury) seen with older systemic imidazoles like oral [[ketoconazole]].

#### **Adverse Effects**
Because it is not administered systemically, the adverse effects of clotrimazole are mild and strictly localized to the site of application:
*   [[Acute Eczematous Dermatitis|Contact dermatitis]]
*   Local burning, stinging, or erythema
*   Vulvar irritation (when used as a vaginal suppository or cream)
*   Mild localized [[edema]]

#### **Comparison with Other Topical Imidazoles**

| Drug | Primary Route/Formulation | Common Indications |
| :--- | :--- | :--- |
| **Clotrimazole** | Cream, troche (lozenge), vaginal pessary | Oropharyngeal candidiasis, Vulvovaginal candidiasis, Tinea infections |
| **[[Miconazole]]** | Cream, buccal tablet, vaginal suppository | Oropharyngeal candidiasis, Vulvovaginal candidiasis, Tinea infections |
| **Ketoconazole** (Topical) | 0.5% cream, foam, gel, shampoo | [[Seborrheic dermatitis]], [[Tinea versicolor]], common dermatophytes |
| **[[Econazole]]** | Topical cream | Broad topical antifungal coverage |

#### **Mnemonic for Clotrimazole**
To remember the key points of Clotrimazole, use the mnemonic **CLOT**:
*   **C** - **[[Candidiasis]]** (Drug of choice for oral, vaginal, and cutaneous Candida)
*   **L** - **Local** use only (Topical creams, troches, pessaries; minimal systemic absorption)
*   **O** - **Oral thrush** (Available uniquely as a dissolving troche/lozenge)
*   **T** - **Tinea infections** (Treats corporis, cruris, pedis)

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
