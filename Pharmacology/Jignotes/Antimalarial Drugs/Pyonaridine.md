---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1182
---

# Pyonaridine

### Pyronaridine

**Overview & Classification**
*   [[Pyonaridine#Pyronaridine|Pyronaridine]] is a highly effective antimalarial agent that is primarily utilized as an ACT partner drug within Artemisinin-based Combination Therapy.
*   It is co-formulated with an artemisinin derivative to ensure rapid clearance of the parasite and to prevent the emergence of resistance.

**Formulation and Dosage Strategy**
*   **Combination Drug:** It is administered as an [[Artesunate]]-Pyronaridine Fixed Dose Combination (FDC).
*   **Dose Ratio:** The pharmacological formulation uses a strict **1:3 dose ratio** of Artesunate to Pyronaridine.

**Clinical Efficacy & Spectrum of Activity**
*   **Global Success Rates:** The clinical efficacy of the Artesunate-Pyronaridine FDC has been extensively tested in endemic regions including China, Thailand, and Africa. In these trials, the combination demonstrated a **>95% success rate** in the treatment of [[Malaria|falciparum malaria]].
*   **Action Against Resistant Strains:** A major clinical advantage of Pyronaridine is its potent activity against multidrug-resistant Plasmodium falciparum as well as Plasmodium vivax.
*   **Approval Status in India:** While clinical trials conducted in India have successfully mirrored the global data (showing a >95% cure rate), this specific [[ACT regimens for Uncomplicated Falciparum Malaria|ACT]] combination has not yet been officially approved for general clinical use in India.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of Artemisinin-based Combination Therapy (ACT) highlighting Pyronaridine's role in eliminating residual Plasmodium parasites to prevent recrudescence

**Mnemonic for Pyronaridine Combination**
*To remember the specific Fixed Dose Combination and its exact ratio, remember:*
**A**lways **P**rotect **1** to **3**
*   **A**rtesunate
*   **P**yronaridine
*   **1:3** (Dose Ratio)

**Summary of Clinical Profile**

| Feature | Details |
| :--- | :--- |
| **Drug Class** | Antimalarial drug (ACT partner drug) |
| **Combination Partner** | Artesunate |
| **FDC Ratio** | 1:3 (Artesunate:Pyronaridine) |
| **Target Pathogens** | [[Malaria\|Plasmodium falciparum]], Plasmodium vivax |
| **Clinical Advantage** | Highly effective against multidrug-resistant malaria |
| **Efficacy Rate** | >95% cure rate in clinical trials |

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
