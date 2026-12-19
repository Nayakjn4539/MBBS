---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1177
---

# Artemether

Artemether is a highly potent, fast-acting semisynthetic artemisinin derivative utilized primarily as a blood schizonticide in the treatment of [[malaria]]. It is highly effective against the asexual erythrocytic stages of [[Malaria\|Plasmodium falciparum]] and Plasmodium vivax. Because it has a very short half-life, it is almost exclusively prescribed in combination with a longer-acting partner drugâ€”most commonly [[lumefantrine]]â€”in a regimen known as Artemisinin-based combination therapy ([[ACT regimens for Uncomplicated Falciparum Malaria|ACT]]).

### Mechanism of Action
Artemether exerts its anti-parasitic effects rapidly during the erythrocytic stage of the malaria parasite life cycle.
* **Intracellular Accumulation:** The drug concentrates in the food vacuole of the intraerythrocytic malaria parasite.
* **Endoperoxide Cleavage:** The core structure of artemether contains a critical endoperoxide bridge. As the parasite digests host [[hemoglobin]], it releases heme-iron. This iron cleaves the endoperoxide bridge of the drug.
* **Free Radical Generation:** Cleavage produces highly reactive, toxic free radicals.
* **Parasite Death:** These free radicals cause oxidative damage to parasitic phospholipid membranes, proteins, and lipids, ultimately leading to the lysis of the parasite and the infected red blood cell.

> [!warning] Diagram Alert
> A schematic of the malaria parasite inside an erythrocyte, showing the digestion of hemoglobin into heme-iron, followed by the cleavage of the endoperoxide bridge of artemether in the food vacuole to produce toxic free radicals that destroy the parasite.

### Pharmacokinetics (ADME)
Artemether possesses a distinct pharmacokinetic profile that necessitates its use in combination therapies to prevent disease recrudescence.

| Parameter | Description |
| :--- | :--- |
| **Absorption** | Orally absorbed but has low bioavailability. Absorption is significantly enhanced when administered with a fatty meal (especially important for its co-formulated partner lumefantrine). |
| **Distribution** | Widely distributed in tissues. Reaches high concentrations rapidly, providing rapid clearance of parasitemia. |
| **Metabolism** | Rapidly metabolized in the liver via the cytochrome P450 system (especially CYP3A4) to its active metabolite, [[dihydroartemisinin]] (DHA). |
| **Excretion** | Short elimination half-life, which precludes its use as a single agent for prophylaxis or monotherapy (which would lead to high recrudescence rates). |

### Therapeutic Uses
1. **Uncomplicated Malaria:** 
   * Formulated as an oral fixed-dose combination tablet: Artemether-lumefantrine (e.g., Coartem). 
   * Used as the first-line ACT for uncomplicated Plasmodium falciparum malaria and chloroquine-resistant Plasmodium vivax.
2. **Severe Malaria:**
   * Used via the intramuscular (IM) route as an alternative when parenteral [[artesunate]] is unavailable.
   * **Dosing:** 3.2 mg/kg IM given on admission, followed by 1.6 mg/kg per day.

### Adverse Effects
Artemether and other artemisinin derivatives are generally very well tolerated. Most adverse effects are mild and self-limiting:
* **Gastrointestinal:** Nausea, vomiting, [[Epidemiology & control of acute diarrheal disease\|diarrhea]], and [[Chronic abdominal pain|abdominal pain]].
* **Cardiac:** High doses may cause prolongation of the [[QT interval]] on an electrocardiogram (ECG).
* **Neurological:** Dizziness, headache, and [[tinnitus]] (rare). (Note: Although high-dose animal studies showed injury to brain stem nuclei, human neurotoxicity has not been reliably reported).
* **Allergic/Dermatologic:** [[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]], [[urticaria]], and skin rash.
* **Hematologic:** Delayed hemolysis, transient reticulopenia, and leucopenia (rare).

### Drug Interactions & Precautions
* **QT Prolonging Agents:** Concurrent administration of artemether with other medications that prolong the QT interval (e.g., antiarrhythmics, Antidepressant Drugs, phenothiazines) increases the risk of dangerous cardiac conduction defects and [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]]. 
* **CYP3A4 Modulators:** Because both artemether and lumefantrine are metabolized by CYP3A4, co-administration with strong CYP3A4 inhibitors (e.g., [[ketoconazole]], [[ritonavir]]) or inducers (e.g., [[rifampin]]) can alter drug plasma concentrations.

### Mnemonic for Artemether
Remember **M.E.T.H.E.R.**
* **M**alaria (First-line for *P. falciparum*)
* **E**ndoperoxide bridge (cleaved by heme-iron)
* **T**oxic free radicals (kill the parasite)
* **H**alf-life is very short
* **E**CG monitoring (can prolong QT interval)
* **R**equires a partner drug (Lumefantrine / ACT)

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
