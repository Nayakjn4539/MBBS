---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1056
---
# Nystatin

### Class and Overview
Nystatin is a macrolide polyene antifungal antibiotic that is structurally and pharmacologically similar to [[Amphotericin B]]. Because it is highly toxic when administered systemically, its clinical use is strictly limited to topical and local applications.

### Mechanism of Action
Nystatin shares its mechanism of action with other polyene antifungals:
1.  **Binding:** The drug binds directly to **[[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]]**, the primary sterol found in the fungal cell membrane (mammalian cell membranes primarily contain [[cholesterol]]).
2.  **Pore Formation:** The polyene molecules group together and insert themselves into the membrane, forming artificial pores or channels.
3.  **Cell Death:** These pores severely alter cell membrane permeability, leading to the leakage of vital intracellular constituents (especially potassium ions and magnesium ions), ultimately causing fungal cell death.

> [!warning] Diagram Alert
> Mechanism of action of polyene antifungals showing Nystatin binding to ergosterol and subsequent pore formation in the fungal cell membrane

### Antimicrobial Spectrum
*   **Highly Active:** Primarily effective against *Candida species* (e.g., *[[Candida albicans]]*).
*   **Ineffective:** Does not have clinical utility against dermatophytes (e.g., *Trichophyton*, *Microsporum*) or bacteria. 

### Pharmacokinetics
*   **Absorption:** Nystatin is very poorly absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], skin, and mucous membranes.
*   **Distribution:** Acts purely locally at the site of application.
*   **Excretion:** When administered orally, it passes through the gut unabsorbed and is excreted unchanged in the feces.
*   **Toxicity Barrier:** It is **highly toxic** for systemic use. It is never administered via intravenous injection or intramuscular injection due to severe systemic toxicity (such as extreme nephrotoxicity).

### Clinical Indications & Routes of Administration
Since it is not absorbed systemically, formulations are designed to treat superficial mycotic infections:

| Indication | Formulation / Administration Route |
| :--- | :--- |
| **Oropharyngeal candidiasis** (Oral thrush) | Oral suspension (used as a "swish and swallow" or "swish and spit" formulation) or buccal lozenges/troches. |
| **[[Candidiasis-Cutaneous#Cutaneous Candidiasis\|Cutaneous candidiasis]]** | Topical ointments, creams, or dusting powders applied to the affected epidermis (e.g., intertrigo, diaper rash). |
| **Intestinal candidiasis** | Oral tablets (provides local effect within the gastrointestinal lumen to treat superinfections). |
| **Vulvovaginal candidiasis** | Vaginal suppositories or vaginal pessaries. |
| **Ocular candidiasis** | Topical drops for corneal and conjunctival fungal infections. |

### Adverse Effects
Because it is not absorbed into the systemic circulation, Nystatin is generally very well tolerated. Side effects are localized and relatively mild:
*   **Oral Administration:** Can cause a distinctly bitter taste, nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]] (especially at higher doses).
*   **Topical Administration:** Rarely causes [[Acute Eczematous Dermatitis|contact dermatitis]], vulvar irritation, or mild local erythema and itching.

### Mnemonic for Nystatin
Remember the key features using the acronym **NYSTATIN**:
*   **N**ot for systemic use (too toxic)
*   **Y**east (*Candida*) infections only
*   **S**wish and swallow (for oral thrush)
*   **T**opical formulations available
*   **A**lters membrane permeability (binds ergosterol)
*   **T**ract (GI) infections treated locally
*   **I**rritation (mild) and bitter taste are main side effects
*   **N**o dermatophyte coverage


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
