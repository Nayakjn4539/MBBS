---
status: pending
tags: []
subject: Radiology
topic: Radiotherapy
up: 245
---

# Radioprotectors

# Radioprotectors in Radiotherapy

Radioprotectors are chemical modifiers administered prior to or during radiotherapy to protect normal, healthy tissues from radiation-induced injury without significantly compromising the tumor-killing effect. They are a critical component of oncological treatment plans when delivering high doses of radiation near vital organs. 

### Mechanism of Action
To understand radioprotectors, one must first understand how radiation damages cells. Radiation primarily utilizes an **indirect mechanism**, where the radiation beam splits water molecules in the cells ($H_2O$) to generate highly reactive **free radicals** (such as the hydroxyl free radical, $OH^{-}$). These free radicals then cause lethal double-strand DNA breaks. 

Radioprotectors work by acting as **free radical scavengers**. They rapidly donate a hydrogen atom to neutralize these reactive oxygen species before they can damage the cellular DNA and cytoskeleton. Because normal tissues typically have better blood supply and different enzymatic profiles than hypoxic tumor tissues, these drugs preferentially concentrate in and protect normal cells.

### Key Radioprotective Agents

Here is a comprehensive breakdown of the most clinically significant radioprotectors:

**1. Sulfhydryl (-SH) Containing Compounds**
These are the most potent direct free-radical scavengers.
*   **Amifostine (WR-2721):** The absolute gold standard and most heavily tested radioprotector. 
*   **Cysteine:** A naturally occurring amino acid that neutralizes free radicals.
*   **Cysteamine:** A decarboxylated derivative of cysteine with strong protective properties.

**2. Cytokines and Hematopoietic Growth Factors**
These agents protect and stimulate the rapid recovery of the highly radiosensitive bone marrow elements.
*   **GM-CSF (Granulocyte-Macrophage Colony-Stimulating Factor):** Boosts the recovery of white blood cell lineages.
*   **Interleukin-1 (IL-1):** Acts synergistically to protect hematopoietic stem cells.

**3. Specific Site Protectors & Others**
*   **Pentoxifylline:** Improves microcirculation and helps mitigate late radiation fibrosis.
*   **Chlorhexidine:** Used as an oral rinse specifically to prevent radiation-induced stomatitis and mucositis in head and neck cancers.
*   **Potassium Iodide (KI):** Administered to competitively block and protect the normal thyroid gland from the uptake of radioactive iodine isotopes.
*   **Melatonin & Zinc Oxide:** Naturally occurring antioxidants and free radical scavengers.

***

### Deep Dive: Amifostine (WR-2721)
Amifostine is an inactive prodrug. Once administered, it is dephosphorylated by the enzyme **alkaline phosphatase** into its active free-thiol metabolite. Because normal tissues have significantly higher concentrations of alkaline phosphatase and better vascularity compared to tumor tissues, the active drug accumulates selectively in normal organs.

**What it Protects:**
*   **Salivary Glands:** Significantly reduces the incidence of severe dry mouth (xerostomia) in patients undergoing radiation for head and neck cancers.
*   **Kidneys:** Protects against nephrotoxicity.
*   **Gastrointestinal Tract (GIT):** Mitigates mucosal damage and radiation enteritis.

**What it DOES NOT Protect:**
*   **Central Nervous System (CNS):** Amifostine is highly hydrophilic and **does not cross the blood-brain barrier**. Therefore, it offers zero radioprotection to the brain and spinal cord. 

***

### Mnemonic for Radioprotectors

To easily remember the list of radioprotective agents for your exams, think of the phrase: 
**CAMP PIGZ** (Imagine setting up a *protecting camp* with *pigs*!)

*   **C** - **C**hlorhexidine & **C**ysteine / **C**ysteamine
*   **A** - **A**mifostine (WR-2721)
*   **M** - **M**elatonin
*   **P** - **P**entoxifylline
*   **P** - **P**otassium Iodide
*   **I** - **I**nterleukin-1 (IL-1)
*   **G** - **G**M-CSF
*   **Z** - **Z**inc Oxide

***

### Differentiating Radioprotectors vs. Radiosensitizers

It is crucial to distinguish radioprotectors from **radiosensitizers**, which are chemical modifiers used to *increase* the lethal effect of radiation on tumor cells (often by mimicking oxygen to fixate DNA damage or by inhibiting DNA repair). 

| Feature | Radioprotectors | Radiosensitizers |
| :--- | :--- | :--- |
| **Core Action** | Prevent the action of free radicals; neutralize reactive oxygen species. | Increase the effect of free radicals on DNA; inhibit cellular repair. |
| **Target Tissue** | Selectively targets **Normal, Healthy Tissue**. | Selectively targets **Hypoxic Tumor Tissue**. |
| **Common Examples** | • Amifostine (WR-2721) <br> • Cysteine / Cysteamine <br> • GM-CSF & IL-1 <br> • Pentoxifylline <br> • Potassium Iodide | • Oxygen (Hyperbaric $O_2$) <br> • Halogenated pyrimidines <br> • Metronidazole / Misonidazole <br> • Cisplatin & 5-Fluorouracil (5-FU) <br> • Hydroxyurea & Gemcitabine |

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
