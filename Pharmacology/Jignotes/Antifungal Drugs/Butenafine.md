---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1083
---

# Butenafine

### Drug Class and Chemistry
Butenafine belongs to a class of antifungal agents known as squalene epoxidase inhibitors. Pharmacologically and mechanistically, it is grouped alongside the [[allylamines]], which include widely used medications such as [[terbinafine]] and naftifine. 

### Mechanism of Action
The primary target of butenafine is the fungal cell membrane, which relies on [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]] for its structural integrity and fluidity. 

1. **Enzyme Inhibition:** Butenafine directly inhibits the enzyme squalene epoxidase.
2. **Pathway Blockade:** Under normal physiological conditions, squalene epoxidase catalyzes the conversion of squalene into squalene epoxide, a critical early step in ergosterol biosynthesis. 
3. **Dual Antifungal Consequence:** 
   * **Ergosterol Depletion:** The blockade prevents the downstream formation of ergosterol, compromising the structural integrity of the fungal cell membrane.
   * **Squalene Accumulation:** The inhibition leads to a rapid intracellular accumulation of unreacted squalene, which forms toxic products within the fungal cell, ultimately leading to fungal cell death. 

> [!warning] Diagram Alert
> Flowchart illustrating the ergosterol biosynthesis pathway, featuring the conversion of squalene to ergosterol, with a prominent block at the squalene epoxidase enzyme highlighting the site of action for butenafine, terbinafine, and naftifine.

### Clinical Utility and Spectrum
Like its mechanistic relatives (terbinafine and naftifine), butenafine is highly effective against dermatophytes, the organisms responsible for the majority of superficial mycotic infections. It is utilized as a topical preparation to treat localized fungal skin infections.

Common indications include:
*   **[[Tinea pedis]]** (Athlete's foot)
*   **[[Tinea cruris]]** (Jock itch)
*   **[[Tinea corporis]]** (Ringworm)

### Comparative Summary of Squalene Epoxidase Inhibitors

| Drug Name | Drug Class | Target Enzyme | Primary Administration Route |
| :--- | :--- | :--- | :--- |
| **Butenafine** | Benzylamine / Squalene Epoxidase Inhibitor | Squalene epoxidase | Topical administration |
| **Terbinafine** | Allylamine | Squalene epoxidase | Oral and Topical |
| **Naftifine** | Allylamine | Squalene epoxidase | Topical administration |

### Mnemonic for Squalene Epoxidase Inhibitors
To remember the drugs that inhibit squalene epoxidase, use the mnemonic **"BNT"** (like the explosive TNT, because they cause toxic squalene buildup that destroys the fungal cell):
*   **B** = **Butenafine**
*   **N** = **Naftifine**
*   **T** = **Terbinafine**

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
