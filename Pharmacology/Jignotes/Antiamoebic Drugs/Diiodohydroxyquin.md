---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1202
---

# Diiodohydroxyquin

### Diiodohydroxyquin (Iodoquinol)

**Classification**
*   **Drug Class:** Luminal amoebicide
*   **Chemical Family:** 8-hydroxyquinoline derivative (halogenated hydroxyquinoline)

**Mechanism of Action**
*   Exerts a direct amoebicidal action primarily against the trophozoites and cysts of *[[Entamoeba histolytica]]* that reside in the intestinal lumen.
*   Because it is poorly absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (GIT), it remains highly concentrated in the gut lumen, making it an excellent agent for local eradication of the parasite. 

> [!warning] Diagram Alert
> Flowchart showing the life cycle of Entamoeba histolytica in the human host, highlighting the specific site of action of Diiodohydroxyquin restricted strictly to the intestinal lumen, contrasting it with tissue amoebicides that act on systemic invasion sites

**Therapeutic Indications**

| Clinical Condition | Role of Diiodohydroxyquin | Co-administered Drug |
| :--- | :--- | :--- |
| **Asymptomatic carriers (Cyst passers)** | Primary monotherapy. Used to eradicate intraluminal cysts, halting transmission and preventing future symptomatic disease. | None required |
| **[[Intestinal amoebiasis]] (Amoebic dysentery)** | Adjunct therapy. Administered to clear the surviving luminal parasites and prevent disease relapse. | [[Metronidazole]] or [[Tinidazole]] |
| **Extraintestinal amoebiasis (e.g., [[Amoebic liver abscess]])** | Adjunct therapy. Used after or alongside tissue amoebicides to eliminate the source of infection in the intestinal reservoir. | Metronidazole or Tinidazole |

*Clinical Note:* When a luminal amoebicide like Diiodohydroxyquin is used in combination with a tissue amoebicide (like metronidazole) for active infections, the therapeutic cure rates safely exceed 90%.

**Adverse Effects and Toxicity**
While its poor systemic absorption generally limits systemic toxicity, some absorption inevitably occurs. Severe side effects historically associated with the 8-hydroxyquinolines have led to alternative luminal agents, such as [[paromomycin]], often being preferred as the drug of choice.
*   **Gastrointestinal:** Nausea, vomiting, diarrhea, and generalized abdominal cramps.
*   **Neurological:** Prolonged therapy or high dosages can trigger severe neurotoxicity, specifically subacute myelo-optic neuropathy (SMON), [[optic neuritis]], and [[Inherited Peripheral Neuropathy|peripheral neuropathy]].
*   **Endocrine:** Because the drug's molecular structure contains iodine, it can induce thyroid enlargement and may interfere with [[thyroid function tests]].
*   **Dermatological:** Pruritus and iodine-induced hypersensitivity reactions.

**Mnemonic for Luminal Amoebicides**
To easily recall the primary luminal agents used to eradicate cysts from the bowel:
**"DIP into the Lumen"**
*   **D** – Antiamoebic Drugs
*   **I** – **Iodoquinol** (Diiodohydroxyquin)
*   **P** – Paromomycin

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
