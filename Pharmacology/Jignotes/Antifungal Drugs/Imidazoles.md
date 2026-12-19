---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1066
---
# Imidazoles

### Imidazoles: Topical and Systemic Antifungal Agents

Imidazoles are a major subclass of azole antifungals that exhibit broad-spectrum fungistatic (and sometimes fungicidal) activity. They are primarily utilized in the management of superficial and mucosal mycoses, although historically they had systemic applications.

#### Mechanism of Action
All azole antifungals, including imidazoles, share a common mechanism of targeting the fungal cell membrane.
*   **Enzyme Inhibition:** They competitively inhibit the fungal [[cytochrome P450]] enzyme known as lanosterol 14-alpha-demethylase.
*   **Ergosterol Depletion:** This enzyme is responsible for converting lanosterol to [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]] (the essential sterol component of the fungal cell membrane).
*   **Membrane Disruption:** The depletion of ergosterol and the subsequent accumulation of toxic 14-alpha-methylated sterols alter membrane fluidity, disrupt enzyme function, and eventually halt fungal growth.

> [!warning] Diagram Alert
> Mechanism of action of azole antifungals showing the blockade of lanosterol to ergosterol conversion at the fungal cell membrane

---

### Classification of Imidazoles

#### 1. Topical Imidazoles
Topical imidazoles are widely used for mucocutaneous fungal infections. They possess a broad spectrum of activity against dermatophytes (e.g., [[Epidermophyton]], [[Microsporum]], [[Trichophyton]]), [[Candida Albicans|Candida]] species, and [[Malassezia Furfur|Malassezia]].

*   **Common Agents:** 
    *   [[Clotrimazole]]
    *   [[Miconazole]]
    *   [[Ketoconazole]] (topical formulations like shampoos/creams)
    *   [[Econazole]]
    *   Butoconazole
    *   [[Oxiconazole]]
    *   Sertaconazole
    *   Sulconazole
    *   Tioconazole

*   **Therapeutic Uses:**
    *   **Dermatophytoses:** [[Tinea corporis]] (ringworm), [[tinea cruris]] (jock itch), and [[tinea pedis]] (athlete's foot).
    *   **Candidiasis:** Vulvovaginal candidiasis (creams/suppositories), [[Candidiasis-Cutaneous#Cutaneous Candidiasis|cutaneous candidiasis]], and oropharyngeal candidiasis (thrush). *Note: Clotrimazole is available as a troche (lozenge), and miconazole as a buccal tablet specifically for oral thrush.*
    *   **Other Fungal Infections:** [[Pityriasis versicolor]] (caused by Malassezia).

*   **Adverse Effects:**
    *   Generally well-tolerated.
    *   Local reactions: [[Acute Eczematous Dermatitis|Contact dermatitis]], vulvar irritation, stinging, erythema, and localized [[edema]].

#### 2. Systemic Imidazoles
Ketoconazole is the prototype systemic imidazole. However, its systemic (oral) use has drastically declined and is now rarely recommended.

*   **Why is Systemic Ketoconazole Rarely Used?**
    *   **Lack of Selectivity:** Unlike newer [[triazoles]] (e.g., [[fluconazole]], [[itraconazole]]), ketoconazole has a high affinity for mammalian cytochrome P450 enzymes.
    *   **Endocrine Disruption:** By blocking mammalian CYP450, it inhibits the synthesis of human [[adrenal steroids]] and gonadal steroids (like [[cortisol]] and [[testosterone]]). This leads to [[adrenal insufficiency]] and anti-androgenic effects such as [[gynecomastia]], decreased libido, and impotence in men, as well as menstrual irregularities in women.
    *   **Severe Hepatotoxicity:** Carries a high risk of severe and potentially fatal liver injury. 
    *   **Massive Drug Interactions:** Being a potent CYP3A4 inhibitor, it dramatically increases the plasma concentrations and toxicity of concurrently administered drugs (e.g., [[Warfarin Sodium|warfarin]], [[cyclosporine]], [[phenytoin]]).

---

### Comparative Summary: Topical vs. Systemic Imidazoles

| Feature | Topical Imidazoles | Systemic Imidazoles (Ketoconazole) |
| :--- | :--- | :--- |
| **Route of Administration** | Creams, ointments, lotions, troches, buccal tablets, vaginal suppositories | Oral tablets |
| **Primary Indications** | Tinea pedis, tinea cruris, tinea corporis, oropharyngeal candidiasis, vulvovaginal candidiasis | Almost obsolete; historically used for systemic mycoses and mucocutaneous infections resistant to topical therapy |
| **Toxicity Profile** | Low; restricted to local irritation, contact dermatitis | High; [[Alcohol Toxicity\|hepatotoxicity]], adrenal insufficiency, gynecomastia |
| **Drug Interactions** | Clinically insignificant | High (potent mammalian CYP450 inhibitor) |

---

### Memory Aids & Mnemonics

**Mnemonic for Systemic Ketoconazole Side Effects:**
**"KETO"**
*   **K** - **K**ills the Liver (Severe hepatotoxicity)
*   **E** - **E**ndocrine disruption (Inhibits steroids -> adrenal insufficiency)
*   **T** - **T**estosterone drop (Gynecomastia, impotence)
*   **O** - **O**ral administration restricted (due to massive CYP450 drug interactions)

**Mnemonic for Common Topical Imidazoles:**
**"C-M-E-K"** (See 'em everywhere!)
*   **C**lotrimazole (Great for thrush troches)
*   **M**iconazole (Great for vaginal creams/buccal tablets)
*   **E**conazole 
*   **K**etoconazole (Great for dandruff/seborrheic dermatitis shampoos)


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
