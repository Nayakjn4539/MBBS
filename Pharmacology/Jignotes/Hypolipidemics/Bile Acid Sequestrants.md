---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 739
---

# Bile Acid Sequestrants

## Bile Acid Sequestrants (Bile Acid-Binding Resins)

### Overview of the Drug Class
Bile Acid Sequestrants are a class of [[hypolipidemic drugs]] used primarily for the management of hyperlipidemia to reduce elevated levels of [[Low Density Lipoprotein|Low-Density Lipoprotein]] ([[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]]). Because these drugs act locally within the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and are not systemically absorbed, they have a unique safety profile, making them particularly useful for specific patient populations.

**Key Drugs in this Class:**
*   [[Cholestyramine]]
*   [[Colestipol]]
*   [[Colesevelam]]

*Mnemonic:* All drugs in this class start with **"Chole-"** or **"Cole-"**, which refers to chole (Greek for bile). 

---

### Mechanism of Action
The human body naturally uses [[cholesterol]] to synthesize [[bile acids]] in the liver. These bile acids are secreted into the biliary tract, facilitate lipid absorption in the intestine, and are then 95% reabsorbed and returned to the liver via the [[enterohepatic circulation]].

Bile Acid Sequestrants lower plasma cholesterol through the following sequential steps:
1.  **Binding in the Gut**: These agents are highly positively charged resins that bind to negatively charged bile acids and [[bile salts]] in the small intestine.
2.  **Prevention of Reabsorption**: The drug-bile acid complex is too large to be absorbed, effectively interrupting the enterohepatic circulation of bile acids.
3.  **Fecal Elimination**: The bound bile acids are excreted in the feces.
4.  **Hepatic Synthesis Activation**: The depletion of returning bile acids triggers the liver to synthesize new bile acids from hepatic stores of cholesterol. 
5.  **Receptor Upregulation**: As hepatic intracellular cholesterol levels drop, the liver upregulates the expression of LDL receptors to pull more cholesterol out of the bloodstream, ultimately reducing plasma LDL cholesterol levels.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of bile acid sequestrants on the enterohepatic circulation and hepatic LDL receptor upregulation

---

### Clinical Indications
*   **Primary Hypercholesterolemia**: Used to lower LDL cholesterol either as monotherapy or as an add-on therapy to statins.
*   **Special Populations**: Because they lack systemic absorption, they are considered the preferred agents for treating [[hyperlipidemia]] in pregnancy and in children.

### Contraindications
*   **Hypertriglyceridemia**: Bile acid sequestrants can increase plasma [[triglycerides]]. They are strictly contraindicated in patients with significantly elevated triglycerides (e.g., > 400 mg/dL).

---

### Adverse Effects
Because these medications remain entirely within the gastrointestinal tract, their side effects are predominantly localized:
*   **Gastrointestinal Disturbances**: Bloating, dyspepsia, flatulence, and constipation are the most common adverse effects of antihyperlipidemic drug therapy using these resins.
*   **Acid-Base Imbalance**: Can cause hyperchloremic acidosis because the resins exchange chloride ions for bile acids in the gut.

### Drug Interactions
By binding compounds in the gastrointestinal tract, these resins can inadvertently bind to and decrease the absorption of other concurrently administered medications and nutrients. 
*   **Decreased Drug Absorption**: They bind free drugs in the intestines, decreasing the plasma concentrations of medications like [[Mycophenolate mofetil]] (MPA), and other narrow therapeutic index drugs (e.g., [[digoxin]], [[Warfarin Sodium|warfarin]], [[thiazide diuretics]]).
*   *Management Strategy*: Other medications should generally be taken 1 to 2 hours before or 4 to 6 hours after the administration of bile acid sequestrants to avoid binding interactions.

---

### Comparison of Agents

| Drug Name | Distinguishing Clinical Features |
| :--- | :--- |
| **Cholestyramine** | Classic first-generation resin; high incidence of gastrointestinal upset; powder formulation that must be mixed with liquid. |
| **Colestipol** | Similar to cholestyramine; contraindicated in patients with triglycerides > 400 mg/dL. |
| **Colesevelam** | Newer generation agent; has the least side effects among the class. Better tolerated by patients with fewer [[drug interactions]] and less gastrointestinal distress. |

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
