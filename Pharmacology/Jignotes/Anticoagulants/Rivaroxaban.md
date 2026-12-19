---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 692
---

# Rivaroxaban

#### Mechanism of Action
Rivaroxaban is a highly selective, direct oral anticoagulant (DOAC). It functions as a direct oral factor Xa inhibitor. By selectively blocking the active site of factor Xa, it halts the coagulation cascade, preventing the conversion of prothrombin to [[Direct Thrombin Inhibitors\|thrombin]], and ultimately inhibiting [[Coagulation Cascade)|fibrin]] clot formation.

> [!warning] Diagram Alert
> flowchart showing the coagulation cascade highlighting the specific inhibition of factor Xa by rivaroxaban preventing the conversion of prothrombin to thrombin

#### Clinical Indications
Rivaroxaban has broad utility in both the prophylaxis and treatment of thrombotic conditions. Its primary indications include:
1. **Non-valvular atrial fibrillation (native valve):** It is the drug of choice (DOC) for the prevention of [[Stroke and Rheumatic Heart Disease|stroke]] and systemic embolization in these patients. It is shown to be more effective than antiplatelet drugs in this setting.
2. **[[Deep vein thrombosis]] (DVT) Prophylaxis:** It is the drug of choice for the prevention of [[venous thromboembolism]] (VTE), specifically post-operative deep vein thrombosis and [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]], particularly following major orthopaedic operations like knee or hip replacement surgeries. In this setting, it has largely surpassed low-dose subcutaneous [[heparin]] and low molecular weight heparins (LMWHs).
3. **Treatment of VTE:** Used for the active treatment of established deep vein thrombosis (DVT) and pulmonary embolism (PE), as well as the prevention of their recurrence.

#### Pharmacological Advantages & Administration
* **Standardized Dosing:** It is administered orally in standard, fixed doses.
* **No Routine Monitoring:** Unlike [[Warfarin Sodium|warfarin]], Rivaroxaban does *not* require routine laboratory monitoring of its anticoagulant effects (such as INR tracking), making it highly convenient for long-term patient compliance.
* **Predictable Pharmacokinetics:** It offers a predictable dose-response relationship.

#### Adverse Effects
The adverse effect profile of Rivaroxaban is generally an extension of its intended pharmacological action, alongside a few drug-specific side effects:
*   **Bleeding:** The most common and predictable adverse effect, which can manifest as minor bruising to life-threatening haemorrhage.
*   **[[Definition and Classification of Anemia|Anaemia]]:** Often secondary to occult or overt blood loss.
*   **Nausea:** Rivaroxaban specifically is noted to commonly cause mild to moderate nausea in patients.

#### Reversal Agent / Antidote
In the event of severe bleeding or the need for emergency surgery, the anticoagulant effect of Rivaroxaban can be reversed.
*   **Specific Antidote:** **Andexanet alfa** is the designated reversal agent used for oral factor Xa inhibitors.

---

### Comparison Table: Rivaroxaban vs. Traditional Anticoagulants

| Feature | Rivaroxaban | Warfarin | Low Molecular Weight Heparins |
| :--- | :--- | :--- | :--- |
| **Drug Class** | Factor Xa inhibitor | Vitamin K antagonist | Indirect Factor Xa inhibitor |
| **Route of Administration** | Oral | Oral | Subcutaneous |
| **Onset of Action** | Rapid | Slow (requires bridging) | Rapid |
| **Routine Lab Monitoring** | Not required | Essential (PT/INR) | Not routinely required |
| **Dietary Interactions** | None significant | High (Vitamin K-rich foods) | None |
| **Specific Antidote** | Andexanet alfa | [[Vitamin K]], [[Blood\|Fresh frozen plasma]] | Protamine sulfate (partial) |

---

### Mnemonics for Rivaroxaban

**1. Decoding the Name:**
To remember the mechanism of action, look at the drug's name itself!
*   riva-**ro-Xa-ban** -> It "**bans**" (inhibits) Factor "**Xa**". 

**2. Remembering the Key Features (RIVA):**
*   **R** - **R**equires NO routine lab monitoring.
*   **I** - **I**nhibits Factor Xa directly.
*   **V** - **V**enous thrombosis (DVT/PE) treatment and prophylaxis.
*   **A** - **A**ndexanet alfa is the specific antidote.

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
