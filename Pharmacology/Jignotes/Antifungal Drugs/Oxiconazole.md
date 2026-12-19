---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1070
---

# Oxiconazole

**Oxiconazole** is a broad-spectrum antifungal agent belonging to the class of topical imidazoles (a subclass of azole antifungals). It is primarily formulated for topical administration to manage superficial mycoses affecting the skin and mucous membranes.

### Mechanism of Action
As an imidazole derivative, oxiconazole targets the fungal cell membrane. 
* It impairs the synthesis of [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]], the essential sterol component of fungal membranes.
* It achieves this by inhibiting the fungal [[cytochrome P450]]-dependent enzyme 14-alpha-demethylase (which normally converts lanosterol to ergosterol).
* The depletion of ergosterol and accumulation of toxic sterol precursors disrupt membrane fluidity, permeability, and function, ultimately arresting fungal growth.

> [!warning] Diagram Alert
> Flowchart demonstrating the pathway of ergosterol synthesis and the specific site of inhibition by imidazoles like oxiconazole at the 14-alpha-demethylase step

### Antimicrobial Spectrum
Oxiconazole possesses a wide range of activity against common pathogenic fungi, specifically:
* **Dermatophytes:** 
  * [[Epidermophyton]]
  * [[Microsporum]]
  * [[Trichophyton]]
* **Yeasts:** 
  * [[Candida Albicans|Candida]] species
  * [[Malassezia Furfur|Malassezia]]

### Therapeutic Indications
Because it is formulated as a topical preparation, oxiconazole is used to treat localized, superficial fungal infections:
* **[[Tinea corporis]]** (ringworm of the body)
* **[[Tinea cruris]]** (jock itch)
* **[[Tinea pedis]]** (athlete's foot)
* **Oropharyngeal candidiasis** (oral thrush)
* **Vulvovaginal candidiasis** (vaginal yeast infections)

### Adverse Effects
Systemic toxicity is virtually nonexistent due to its topical route of administration and minimal systemic absorption. However, localized adverse dermatological reactions can occur at the application site:
* **[[Acute Eczematous Dermatitis|Contact dermatitis]]** 
* **Vulvar irritation** (commonly seen when applied for vulvovaginal candidiasis)
* Localized **[[edema]]**

### Summary Table

| Pharmacological Feature | Description |
| :--- | :--- |
| **Drug Class** | Topical imidazole |
| **Target Enzyme** | 14-alpha-demethylase |
| **Cellular Target** | Fungal cell membrane (Ergosterol) |
| **Primary Route** | Topical application |
| **Systemic Toxicity** | Rare / Not applicable |

### Mnemonic
To remember the clinical profile of Oxiconazole, remember **OXI** and **ICE**:
* **OXI**conazole treats the **O**uter **X**-treme **I**nfections (superficial skin mycoses like Tinea and cutaneous Candida).
* Side effects are **ICE**: 
  * **I**rritation (vulvar/skin)
  * **C**ontact dermatitis
  * **E**dema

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
