---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1167
---

# Piperaquine 

Piperaquine is a potent antimalarial drug chemically classified as a 4-aminoquinoline. It is primarily utilized as a long-acting partner drug in Artemisinin-based combination therapy (ACT) for the treatment of uncomplicated [[malaria]].

### Role in Artemisinin-Based Combination Therapy (ACT)
Because artemisinin derivatives are rapid-acting but also rapidly eliminated (short half-life), they are paired with slower-acting, slower-eliminated partner drugs with distinct mechanisms of action. 
* **Mechanism within ACT:** While the artemisinin component rapidly reduces the parasite biomass and resolves clinical symptoms, piperaquine acts to clear any residual parasites that survive the initial artemisinin-induced clearance. 
* **Extended Prophylaxis:** Due to its prolonged elimination half-life, piperaquine exerts a sustained post-treatment prophylactic effect that can last for up to 6 weeks. This extended action prevents recurrent parasitemias and is advantageous even when [[primaquine]] is co-administered to achieve a radical cure.

### Clinical Efficacy and Superiority
* **Comparative Efficacy:** Clinical studies and meta-analyses have demonstrated that the dihydroartemisinin-piperaquine combination is superior to artemether-lumefantrine, artesunate-sulfadoxine-pyrimethamine, and artesunate-amodiaquine for preventing recurrent parasitemias before day 28.
* **Long-Term Control:** The extended prophylactic window of piperaquine provides an improved post-treatment safety net against reinfection in high-transmission settings.

> [!warning] Diagram Alert
> Flowchart comparing the elimination half-lives of fast-acting artemisinin derivatives versus long-acting partner drugs like piperaquine in ACT regimens, highlighting the prolonged post-treatment prophylactic window of piperaquine

### Common Fixed-Dose Combinations (FDCs)
Piperaquine is exclusively recommended for use in combination with fast-acting antimalarials to prevent the emergence of [[drug resistance]].

| Combination Regimen | Standard Adult Dosage / Components | Clinical Notes |
| :--- | :--- | :--- |
| **[[Dihydroartemisinin]] + Piperaquine** | Dihydroartemisinin 40 mg + Piperaquine 320 mg | A widely utilized first-line ACT with high efficacy and prolonged prophylactic benefit. |
| **[[Arterolane]] + Piperaquine** | Arterolane maleate 150 mg + Piperaquine 750 mg once daily for 3 days | Approved for adults. Synthetic ACT alternative providing highly effective schizonticidal action. |

### Parasite Resistance
While highly effective, emerging drug resistance poses a threat to piperaquine-containing regimens in specific geographic pockets.
* **Failure Rates in Southeast Asia:** Increased rates of clinical failure of the dihydroartemisinin-piperaquine combination have been documented in regions such as Cambodia.
* **Genetic Markers:** Treatment failures are strongly associated with specific genetic mutations in the Plasmodium falciparum parasite, notably a triple mutant pattern that includes the **kelch13 C580Y mutation**.

### 🧠 Mnemonics for Piperaquine

**1. The "CAP" of 4-Aminoquinolines**
To remember the drugs belonging to the 4-aminoquinolines class:
* **C** - [[Chloroquine]]
* **A** - [[Amodiaquine]]
* **P** - Piperaquine

**2. Piperaquine's "PAD" (Where the parasite rests and gets killed!)**
To remember the specific fast-acting drugs that piperaquine is combined with:
* **P** - Piperaquine partners with:
* **A** - Arterolane
* **D** - Dihydroartemisinin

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
