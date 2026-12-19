---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1185
---

# ACT regimens for Uncomplicated Falciparum Malaria

### Rationale for Artemisinin-based Combination Therapy (ACT)

Artemisinin-based combination therapy is the global standard of care recommended by the [[World Health Organization#World Health Organization|World Health Organization]] (WHO) for the treatment of uncomplicated falciparum malaria. 

*   **Mechanism of Synergy:** ACT regimens combine a fast-acting artemisinin derivative (which rapidly reduces the parasite biomass and quickly resolves clinical symptoms) with a longer-acting partner drug (which eliminates residual parasites to prevent recrudescence).
*   **Prevention of [[Drug Resistance]]:** Monotherapy with any artemisinin derivative is strictly prohibited, as the short half-life of these drugs can rapidly lead to drug resistance if used alone. 
*   **Standard Duration:** A complete course of an ACT regimen is typically administered over 3 days.

### Standard ACT Regimens

| ACT Regimen | Components & Administration | Key Clinical Points |
| :--- | :--- | :--- |
| **[[Artesunate]] + Sulfadoxine-Pyrimethamine (AS+SP)** | Artesunate (3 days) + Sulfadoxine-Pyrimethamine (single dose on day 1) | First-line treatment in most regions of India. Contraindicated in areas with known SP resistance. |
| **Artemether-Lumefantrine (AL)** | [[Artemether]] + [[Lumefantrine]] (6-dose regimen over 3 days) | First-line treatment in North-Eastern Indian states and many African countries. Lumefantrine is highly lipophilic; absorption is markedly increased when taken with a fatty meal. |
| **Artesunate-Amodiaquine (AS+AQ)** | Artesunate + [[Amodiaquine]] | Highly effective in African countries. Overcomes chloroquine resistance. Can cause [[neutropenia]] if used in patients on antiretroviral therapy. |
| **Artesunate-Mefloquine (AS+MQ)** | Artesunate + [[Mefloquine]] | Used heavily in Southeast Asia for multidrug-resistant malaria. Mefloquine limits its use due to poor tolerability. |
| **Dihydroartemisinin-Piperaquine (DHA-PPQ)** | [[Dihydroartemisinin]] + [[Piperaquine]] | Convenient once-daily dosing. Piperaquine has a very long half-life, providing prolonged post-treatment prophylaxis. |

> **Mnemonic:** To remember the common partner drugs paired with Artemisinin derivatives, remember **"S**ome **P**eople **L**ike **A**wesome **M**alaria **P**ills!**"**
> *   **S**ulfadoxine-**P**yrimethamine
> *   **L**umefantrine
> *   **A**modiaquine
> *   **M**efloquine
> *   **P**iperaquine

### National Guidelines ([[National Vector Borne Disease Control Program - Malaria\|NVBDCP]] - India)

According to the National Vector Borne Disease Control Programme (NVBDCP), the treatment algorithm for Plasmodium falciparum malaria is heavily regionally defined:

*   **Rest of India:** Artesunate (3 days) + Sulfadoxine-Pyrimethamine (single dose).
*   **North-Eastern States:** Artemether-Lumefantrine (AL) over 3 days (due to high levels of SP resistance).
*   **Transmission Blocking:** Regardless of the ACT regimen chosen, a single dose of [[Primaquine]] (0.75 mg/kg body weight, recently revised to 0.25 mg/kg by WHO guidelines) must be administered on Day 2. Primaquine possesses potent gametocidal activity, meaning it actively kills circulating gametocytes and breaks the cycle of mosquito transmission.

> [!warning] Diagram Alert
> Flowchart demonstrating the selection algorithm of ACT based on regional drug resistance patterns and patient pregnancy status

### Important Pharmacological Considerations & Adverse Effects

*   **Artemisinin derivatives:** Generally very safe and well-tolerated. May cause mild gastrointestinal upset, dizziness, or rare delayed hemolysis.
*   **Mefloquine:** Highly associated with neuropsychiatric reactions (vivid dreams, ataxia, hallucinations, psychosis, and convulsions). Strictly contraindicated in cerebral malaria or patients with underlying psychiatric disorders.
*   **Lumefantrine:** Causes QT prolongation. Should be used cautiously with other arrhythmogenic drugs. 
*   **Amodiaquine:** Although long-term prophylactic use is associated with [[Alcohol Toxicity|hepatotoxicity]] and [[agranulocytosis]], the short 3-day acute treatment course is generally safe.

### Treatment in Special Populations

#### Pregnancy
*   **First Trimester:** ACT regimens are generally avoided unless absolutely necessary to save the mother's life. The preferred regimen is [[Quinine]] + [[Clindamycin]] for 7 days.
*   **Second and Third Trimesters:** ACT regimens are considered safe and are the recommended first-line treatment.
*   **Primaquine:** Strictly contraindicated throughout the entirety of pregnancy due to the risk of fetal hemolysis (the fetus is relatively G6PD deficient).

#### Children
*   Dosages of all ACT regimens are strictly weight-based.
*   Sulfadoxine-Pyrimethamine should be avoided in infants less than 1 month of age.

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
