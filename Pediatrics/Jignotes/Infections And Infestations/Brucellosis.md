---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 220
---

# Brucellosis

#### **Introduction**
* An important **bacterial zoonotic disease**.
* Commonly referred to as **Undulant fever** or **Malta fever**.

#### **Etiology**
* **Causative Agent**: Four species of the genus ***[[Brucella]]***. 
* ***B. melitensis*** is noted to be a very virulent species.
* **Reservoir**: Typical animal hosts include cattle-grazing sheep, dogs, and buffaloes.

#### **Mode of Transmission**
*Mnemonic for Mode of Spread:* **FACT**
* **F**oodborne: Ingestion of raw milk, dairy products (e.g., cheese), and raw fresh vegetables grown in soil or water contaminated with the excreta of infected animals.
* **A**irborne: Inhalation of aerosolized bacteria in high-risk environments such as cowsheds and slaughterhouses.
* **C**ontact (Direct): Handling or coming into direct contact with infected tissues.
* **T**ransplacental: Mother-to-fetus transmission is rare.

#### **Clinical Features & Complications**
* May present as an uncomplicated infection or progress to involve specific organ systems.
* Complicated disease may feature cardiac involvement or CNS involvement (e.g., it is a recognized bacterial cause of **acute encephalitis syndrome**). 

#### **Treatment**
Management depends on the severity and presence of complications, relying on prolonged courses of antimicrobial therapy:

**Uncomplicated Brucellosis**
Standard antimicrobial regimens include combinations of the following:
* **[[Gentamicin]]**: 5 mg/kg/day IM/IV for 2 weeks.
* **[[Streptomycin]]**: 15–30 mg/kg/day IM for 2 weeks.
* **[[Rifampicin]]**: 20 mg/kg/day orally for 6 weeks.

**Complicated Brucellosis**
In cases involving the cardiac or central nervous systems:
* **Drug combination**: **[[Doxycycline]]** + **Rifampicin** + **Gentamicin**.
* **Duration**: Extended therapy for 6 months.

#### **Prognosis**
* The prognosis is generally good provided that appropriate antimicrobial treatment is instituted.

#### **Prevention**
* Early diagnosis and prompt treatment of cases.
* **[[Pasteurization of milk]]** to eliminate foodborne risks.
* **Protective measures**: Emphasizing personal hygiene and protective gear for at-risk occupational groups (e.g., shepherds and milkmen).

> [!warning] Diagram Alert
> Flowchart illustrating the transmission cycle of Brucella species from animal reservoirs to humans via foodborne, airborne, and contact routes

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
