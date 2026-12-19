---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1199
---

# Dilozanide furoate

### Diloxanide Furoate

Antiamoebic Drugs is a highly effective synthetic luminal amoebicide used extensively in the management of infections caused by *[[Entamoeba histolytica]]*.

#### Mechanism of Action & Pharmacokinetics
*   **Site of Action:** It acts directly on the trophozoites present within the gut lumen which are responsible for forming cysts. 
*   **Tissue Activity:** It is strictly a luminal agent and is *not* effective against tissue trophozoites (e.g., those invading the intestinal wall or causing extraintestinal amoebiasis such as an [[amoebic liver abscess]]).
*   **Metabolism:** Following oral administration, the drug is split in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] into diloxanide and furoic acid.
*   **Absorption:** The diloxanide moiety is only partly absorbed. The crucial unabsorbed portion remains in the gut to exert its local antiamoebic activity.

> [!warning] Diagram Alert
> Flowchart depicting the metabolism of Diloxanide furoate in the gut lumen into diloxanide and furoic acid, highlighting its local action on intraluminal cysts and trophozoites

#### Clinical Indications (Therapeutic Uses)
*   **Asymptomatic amoebic carriers (Cyst Passers):** It is the drug of choice for completely eradicating the cysts in patients who are shedding cysts but show no symptoms, achieving an 80–90% cure rate.
*   **Mild [[Intestinal amoebiasis]]:** Preferred agent for mild, non-invasive intestinal cases.
*   **Adjuvant Therapy in Severe/Extraintestinal Amoebiasis:** In cases of severe amoebic dysentery or extraintestinal amoebiasis, it is administered concurrently with or immediately following a tissue amoebicide (like [[metronidazole]] or [[tinidazole]]) to achieve complete eradication of the organism (both trophozoites and cysts) and prevent clinical relapse.

#### Dosage and Administration
| Patient Group | Recommended Dose | Duration |
| :--- | :--- | :--- |
| **Adults** | 500 mg T.D.S. (three times a day) | 5 to 10 days |
| **Children** | 20 mg/kg/day in divided doses | 5 to 10 days |

**Common Formulations & Fixed-Dose Combinations (FDCs):**
*   **Single agent:** FURAMIDE, AMICLINE (0.5 g tablet).
*   **With Tinidazole:** TINIBA-DF (diloxanide furoate 250 mg + tinidazole 150 mg) and TINIBA-DF FORTE (500 mg + 300 mg).
*   **With Metronidazole:** ENTAMIZOLE (250 mg + metronidazole 200 mg) and ENTAMIZOLE FORTE (500 mg + 400 mg).

#### Adverse Effects
Diloxanide furoate is generally very well tolerated. The side effects are usually mild and restricted to the gastrointestinal tract or skin:
*   **Gastrointestinal:** Flatulence (most common), occasional nausea.
*   **Dermatological:** Skin rashes, itching, and rarely [[urticaria]].

#### Mnemonic for Diloxanide Furoate
Remember **"DILOX"**:
*   **D**rug of choice for asymptomatic carriers (cyst passers)
*   **I**ntestinal lumen only (No tissue activity)
*   **L**uminal amoebicide
*   **O**nly side effects: flatulence, nausea, and rash
*   **X**-out the cysts (given after metronidazole to kill surviving cysts)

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
