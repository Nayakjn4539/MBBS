---
status: pending
tags: []
subject: Radiology
topic: Radiotherapy
up: 244
---

# Radiosensitizers

# Radiosensitizers in Radiotherapy

**Definition and Mechanism of Action**
Radiosensitizers are chemical modifiers or pharmacological agents that amplify the lethal effects of ionizing radiation on tumor cells. Radiotherapy primarily works by generating free radicals (like hydroxyl radicals from water) that cause double-strand DNA breaks. Radiosensitizers enhance this process by either increasing the generation of these free radicals or by preventing the tumor cells from repairing the radiation-induced DNA damage. 

**The Oxygen Effect and Hypoxia**
To understand radiosensitizers, one must understand the role of oxygen. Oxygen is the most potent naturally occurring radiosensitizer because it "fixes" or makes permanent the free radical damage done to the tumor DNA. As tumors enlarge, their central cells outgrow their blood supply and become hypoxic (oxygen-deprived), making them highly resistant to radiation therapy. Many radiosensitizers are specifically designed to overcome this hypoxic resistance.

### Classification of Radiosensitizers

**1. Hypoxic Cell Sensitizers**
These agents specifically target the oxygen-deprived cells at the core of solid tumors, making them susceptible to radiation destruction.
*   **Hyperbaric Oxygen:** Administering 100% oxygen under high pressure directly increases tissue oxygenation, combating tumor hypoxia and enhancing free radical generation.
*   **Oxygen Mimetics (Nitroimidazoles):** Agents such as **Misonidazole** and **Metronidazole** act as chemical substitutes for oxygen. They mimic oxygen by drawing electrons away from DNA free radicals, stabilizing the radiation-induced DNA breaks and making the damage permanent so the cancer cell cannot recover.

**2. Non-Hypoxic Cell Sensitizers**
These agents sensitize all tumor cells, regardless of their oxygenation status, usually by altering the structural integrity of the cell's DNA.
*   **Halogenated Pyrimidines:** The most common example is **BUDR** (Bromodeoxyuridine). Because its structure is very similar to the DNA base thymidine, it gets falsely incorporated into the DNA of rapidly dividing tumor cells. This makes the DNA chain structurally weaker and significantly more prone to breaking when struck by radiation X-rays or gamma rays.

**3. Antineoplastic / Chemotherapeutic Drugs**
When certain chemotherapy drugs are administered concurrently with radiation (chemoradiotherapy), the cancer cell kill rate can increase twofold. These drugs inhibit DNA repair enzymes or disrupt the cell cycle, perfectly complementing the radiation damage. 
*   **5-Fluorouracil (5-FU):** Disrupts pyrimidine synthesis, leaving tumor cells unable to repair radiation damage.
*   **Cisplatin:** Cross-links DNA, compounding the strand breaks caused by the radiation beam.
*   **Other key agents:** **Actinomycin-D**, **Bleomycin**, **Gemcitabine**, and **Hydroxyurea**.

*Crucial Exam Point:* **Cyclophosphamide is NOT a radiosensitizer**, a fact frequently tested in multiple-choice questions.

### Summary Table of Radiosensitizers

| Category | Specific Agents | Core Mechanism of Action |
| --- | --- | --- |
| **Hypoxic Sensitizers** | <ul><li>Hyperbaric Oxygen</li><li>Misonidazole</li><li>Metronidazole</li></ul> | <ul><li>Directly increases $O_2$ tension</li><li>Chemically mimics oxygen</li><li>Prevents DNA repair by fixing free radical damage</li></ul> |
| **Non-Hypoxic Sensitizers** | <ul><li>Halogenated Pyrimidines (BUDR)</li></ul> | <ul><li>Incorporates into tumor DNA</li><li>Weakens the DNA backbone, making it brittle to radiation</li></ul> |
| **Chemotherapeutic Agents** | <ul><li>Cisplatin</li><li>5-Fluorouracil (5-FU)</li><li>Hydroxyurea</li><li>Actinomycin-D</li><li>Bleomycin</li><li>Gemcitabine</li></ul> | <ul><li>Inhibits cellular DNA repair mechanisms</li><li>Synergistically halts the cell cycle</li><li>Increases overall tumor cell kill rate twofold</li></ul> |

### Easy Memory Aid (Mnemonic)

To easily remember the most important Radiosensitizers for exams, use the mnemonic:
**High Oxygen Makes Cancer 5-times Better**

*   **H** = **H**alogenated pyrimidines (BUDR) / **H**ydroxyurea
*   **O** = **O**xygen (Hyperbaric)
*   **M** = **M**etronidazole / **M**isonidazole
*   **C** = **C**isplatin
*   **5** = **5**-Fluorouracil (5-FU)
*   **B** = **B**leomycin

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
