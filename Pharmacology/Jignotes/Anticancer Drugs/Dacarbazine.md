---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1246
---

# Dacarbazine

### Dacarbazine (DTIC)

Dacarbazine is an antineoplastic agent classified under [[alkylating agents]]. Specifically, it is a triazene derivative and acts as a methylating agent to destroy rapidly proliferating cancer cells.

#### Mechanism of Action
Dacarbazine is a prodrug that requires metabolic activation to exert its cytotoxic effects. 
1. **Hepatic Activation:** It undergoes an N-demethylation reaction catalyzed by hepatic cytochrome P450 enzymes.
2. **Intermediate Formation:** This activation produces the active metabolite, MTIC (methyl-triazeno-imidazole-carboxamide).
3. **Alkylating Moiety:** Spontaneous cleavage of MTIC in the target cell yields a methyl diazonium ion.
4. **DNA Damage:** The methyl diazonium ion acts as an alkylating moiety, adding methyl groups to [[DNA]] bases, which depolymerizes the DNA strand, interferes with nucleic acid synthesis, and triggers [[apoptosis]].

> [!warning] Diagram Alert
> flowchart showing the metabolic activation of dacarbazine in the liver to MTIC and its subsequent methylation of DNA

#### Pharmacokinetics
* **Administration:** Administered exclusively via the intravenous route (IV).
* **Distribution:** Unlike its chemical relative [[temozolomide]], dacarbazine does not readily cross the Blood-Brain Barrier. 
* **Metabolism:** Extensive hepatic metabolism is required for activation.
* **Excretion:** The metabolites are predominantly excreted via the kidneys into the urine.

#### Therapeutic Uses
Dacarbazine is primarily utilized in combination chemotherapy regimens. 

| Indication | Clinical Context & Regimens |
| :--- | :--- |
| **Hodgkin's disease** | A cornerstone of the classic **ABVD regimen** (Adriamycin, Bleomycin, [[Vinblastine]], Dacarbazine). |
| **[[Malignant melanoma]]** | Used as a single agent or in combination for advanced or metastatic cases. |

#### Adverse Effects
Because dacarbazine targets rapidly dividing cells, its toxicity profile affects multiple fast-turnover tissues.
* **Gastrointestinal toxicity:** Severe nausea and vomiting are extremely common (highly emetogenic).
* **Hematological toxicity:** Myelosuppression (such as [[leukopenia]] and [[Drug Induced Thrombocytopenia|thrombocytopenia]]) is a major dose-limiting adverse effect.
* **Neurological toxicity:** Can cause [[Inherited Peripheral Neuropathy|peripheral neuropathy]].
* **Systemic Effects:** Flu-like symptoms (fever, myalgia, malaise).
* **Local Reactions:** Pain at the injection site or [[tissue necrosis]] if extravasation occurs.

#### Dosage and Administration
*Note: Dosage is guided by [[Normal maintenance fluid and electrolyte requirements|body surface area]] or [[Obesity|body weight]] and varies based on the specific protocol.*

| Condition | Typical Dosage Regimen |
| :--- | :--- |
| **Hodgkin's disease** | 3.5 mg/kg IV on day 1 and day 15 of a 4-week cycle. |
| **Malignant melanoma** | 3.5 mg/kg/day IV for 10 days; repeated after 4 weeks. |

#### ðŸ§  Mnemonic for Dacarbazine: **"DACAR"**
* **D** - **DNA methylation** (mechanism of action via MTIC)
* **A** - **ABVD regimen** (for Hodgkin's lymphoma)
* **C** - **[[Cytochrome P450]]** (requires hepatic activation, unlike temozolomide)
* **A** - **Adverse effects** (severe nausea/vomiting, myelosuppression)
* **R** - **Route** is strictly IV injection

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
