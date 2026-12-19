---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1198
---

# Luminal Amoebicides

Luminal amoebicides are a specific class of antiamoebic drugs that act directly on the parasite, primarily [[Entamoeba histolytica]], located within the bowel lumen. Because these agents are poorly absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], they fail to reach therapeutic concentrations in the systemic circulation or tissues, making them ineffective as standalone treatments for invasive forms of [[amoebiasis]].

#### Clinical Indications
*   **Asymptomatic Carriers (Cyst Passers):** They are the treatment of choice for patients who are asymptomatic but shed cysts in their feces, preventing the transmission of the disease. 
*   **Adjuvant Therapy:** They are always administered following or concurrently with mixed amoebicides or systemic amoebicides (such as [[metronidazole]] or [[tinidazole]]) in the treatment of [[intestinal amoebiasis]] (amoebic dysentery) and extraintestinal amoebiasis (e.g., [[amoebic liver abscess]]). Their role here is to eradicate surviving amoebic cysts in the colon and prevent relapse.

> [!warning] Diagram Alert
> flowchart showing the life cycle of Entamoeba histolytica and anatomical sites of action of luminal versus systemic amebicidal drugs

#### Mnemonic for Luminal Amoebicides
To remember the primary luminal agents, think of taking a **DIP** into the lumen:
*   **D** - Antiamoebic Drugs
*   **I** - Iodoquinol (8-Hydroxyquinolines)
*   **P** - [[Paromomycin]]

---

### Key Luminal Agents 

#### 1. Diloxanide Furoate
*   **Mechanism of Action:** It is a highly effective luminal amoebicide that directly kills trophozoites in the intestine. 
*   **Pharmacokinetics:** In the gut, it splits into diloxanide and furoic acid. While diloxanide is partially absorbed, the unabsorbed portion remains in the gut to exert its amoebicidal action. 
*   **Dosage:** The standard dose is 500 mg orally three times a day (TDS) for 5 to 10 days. It is often supplied as a fixed-dose combination with metronidazole or tinidazole for convenience in treating active infections.
*   **Adverse Effects:** It is generally very well tolerated. Mild side effects include flatulence, occasional nausea, pruritus (itching), and rarely [[urticaria]].

#### 2. Paromomycin
*   **Classification:** It is an aminoglycoside antibiotic.
*   **Mechanism & Pharmacokinetics:** When administered orally, it is virtually unabsorbed and remains confined to the gastrointestinal tract, making it highly effective at eradicating luminal *E. histolytica*.
*   **Clinical Status:** It is often considered the [[Drugs for Threadworm#Drug of Choice|drug of choice]] among luminal agents because it avoids the severe neurological side effects associated with the 8-hydroxyquinolines. 
*   *Note:* Though used orally for luminal amoebiasis, paromomycin can also be administered intramuscularly (IM) for the treatment of [[visceral leishmaniasis]] (Kala-azar).

#### 3. Iodoquinol and [[Quiniodochlor]] (8-Hydroxyquinolines)
*   **Mechanism:** These are halogenated hydroxyquinoline derivatives effective against luminal forms of the parasite.
*   **Toxicity:** Their use has significantly declined due to severe neurotoxic potential. Prolonged use or high doses of related drugs (like clioquinol) have been firmly linked to subacute myelo-optic neuropathy (SMON). Because of this risk, paromomycin and diloxanide furoate are heavily preferred over this class.

---

### Summary of Luminal Amoebicides

| Drug | Key Features | Major Adverse Effects |
| :--- | :--- | :--- |
| **Diloxanide furoate** | Highly effective for asymptomatic cyst passers; often combined with metronidazole for invasive disease. | Flatulence, nausea, pruritus. |
| **Paromomycin** | An aminoglycoside antibiotic confined to the gut; current luminal drug of choice. | Mild gastrointestinal upset (when given orally). |
| **Iodoquinol** | Halogenated hydroxyquinoline; largely obsolete due to toxicity risks. | Subacute myelo-optic neuropathy (SMON). |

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
