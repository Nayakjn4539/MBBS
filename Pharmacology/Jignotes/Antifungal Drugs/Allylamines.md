---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1078
---

# Allylamines

### Overview of Allylamines
Allylamines represent a class of synthetic antifungal agents that are highly active against dermatophytes and somewhat less active against yeasts. They are primarily used for the management of superficial fungal infections, particularly those affecting the skin, [[hair]], and [[Nail#Nails|nails]]. 

The most prominent drugs in this class include:
*   **[[Terbinafine]]** (Available as oral and topical formulations)
*   **Naftifine** (Topical use only)
*   **[[Butenafine]]** (A benzylamine derivative, pharmacologically and clinically grouped with allylamines; topical use only)

### Mechanism of Action
Allylamines exert their fungicidal activity by interfering with the early steps of fungal lipid biosynthesis. 
1.  They selectively and non-competitively inhibit the fungal enzyme squalene epoxidase.
2.  This inhibition blocks the conversion of squalene to squalene epoxide.
3.  The blockade results in two major downstream effects:
    *   **Deficiency of Ergosterol:** Decreased production of [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]], an essential structural component of the fungal cell membrane, compromising membrane integrity and function.
    *   **Accumulation of Squalene:** Massive intracellular accumulation of squalene, which generates toxic reactive products that directly cause fungal cell death.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of allylamines blocking squalene epoxidase in the ergosterol biosynthesis pathway

### Pharmacokinetics of Terbinafine (The Prototype)
Since Terbinafine is the only systemically administered allylamine, understanding its pharmacokinetics is highly testable:
*   **Absorption:** Well absorbed after oral administration, but its systemic bioavailability is only ~40% due to extensive first-pass hepatic metabolism. 
*   **Distribution:** Extremely lipophilic and keratophilic. It extensively accumulates in [[sebaceous glands]], skin, nails, and adipose tissue.
*   **Half-life:** The initial plasma half-life is about 12 hours, but because it slowly leaches out from adipose tissue and keratin-rich tissues, the terminal half-life at steady state extends to 200–400 hours.
*   **Excretion:** Its metabolites are largely excreted in the urine.

### Clinical Uses
Oral and topical allylamines are deployed based on the site and severity of the dermatophytosis:

| Indication | Preferred Route | Notes |
| :--- | :--- | :--- |
| **[[Onychomycosis]]** (fungal nail infection) | Oral | Terbinafine (250 mg/day) is the drug of choice. Superior to [[itraconazole]] and griseofulvin. Therapy lasts 6 weeks for fingernails and 12 weeks for toenails. |
| **[[Tinea capitis]]** (scalp ringworm) | Oral | Highly effective against *Trichophyton tonsurans*, a common cause of tinea capitis. |
| **[[Tinea pedis]]** (athlete's foot) | Topical / Oral | Topical terbinafine, naftifine, or butenafine is usually sufficient. Severe cases may require oral therapy. |
| **[[Tinea corporis]]** & **[[Tinea cruris]]** | Topical | Typically respond well to topical formulations applied 1-2 times daily. |

### Adverse Effects & Contraindications
Oral terbinafine is generally well tolerated, but systemic therapy carries specific risks:
*   **Common (Mild):** Gastrointestinal distress (nausea, diarrhea, dyspepsia), headache, taste disturbances, and mild skin rash.
*   **Rare but Severe:** 
    *   **Hepatotoxicity:** Can cause fatal liver failure. Baseline and periodic monitoring of [[liver function tests]] (LFTs) is mandatory.
    *   **Hematological:** Severe [[neutropenia]] and pancytopenia. 
    *   **Dermatological:** Severe hypersensitivity reactions, including [[Stevens-Johnson syndrome]] and [[toxic epidermal necrolysis]].
*   **Contraindications:** 
    *   Should be avoided in patients with marked azotemia or chronic hepatic failure.
    *   Systemic therapy should be postponed during pregnancy and [[Physiology of Lactation|lactation]].

### Drug Interactions
Though terbinafine does not broadly inhibit the cytochrome P450 system to the extent of azole antifungals, its own metabolism is affected by CYP enzyme inducers and inhibitors:
*   **[[Rifampin]]:** Enhances the clearance of terbinafine, significantly decreasing its plasma concentrations.
*   **[[Cimetidine]]:** Inhibits the clearance of terbinafine, increasing its plasma concentrations.

### Funny Mnemonic
**"Ally's Turban Needs Butter"** 
*   **Ally** = Allylamines class
*   **Turban** = Terbinafine
*   **Needs** = Naftifine
*   **Butter** = Butenafine

**"Squeeze the Squalene out of the Turban"**
*   **Squeeze** = inhibits Squalene epoxidase
*   **Turban** = Terbinafine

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
