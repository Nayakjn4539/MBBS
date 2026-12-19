---
status: pending
tags: []
subject: Physiology
topic: Blood Coagulation
up: 473
---

# Fibrinolysis

**Definition and Core Concept**
Fibrinolysis is the essential physiological mechanism responsible for the dissolution of a blood clot following vascular injury. 
* Its primary role is to check the spread of the clot beyond the site of injury, ensuring that normal vascular patency is maintained. 

> [!warning] Diagram Alert
> Flowchart of the fibrinolysis pathway showing the conversion of plasminogen to plasmin and the subsequent degradation of fibrin into FDPs

**Mechanism of Action**
* **Initiation:** The process is primarily initiated and driven by the active proteolytic enzyme Fibrinolytics. 
* **Target:** Plasmin systematically breaks down the cross-linked [[Coagulation Cascade)|fibrin]] threads that form the structural framework of the definitive hemostatic plug.
* **Negative Regulation:** [[High Density Lipoprotein|Lipoprotein(a)]] or Lp(a), which contains an outer coat consisting of apo(a), directly interferes with fibrinolysis by down-regulating the generation of plasmin. 

*(Note: The following detailed biochemical pathway is not from the provided sources, and you may want to independently verify this information for your studies.)*
* *Plasminogen Activation:* The inactive circulating precursor plasminogen is converted into active plasmin by endothelial-derived tissue plasminogen activator (t-PA) and urokinase-type plasminogen activator (u-PA). 
* *Endogenous Inhibitors:* The pathway is tightly restricted by inhibitors to prevent excessive bleeding, mainly plasminogen activator inhibitor-1 (PAI-1) which inhibits t-PA, and alpha-2 antiplasmin which neutralizes free circulating plasmin.

**Clinical and Applied Physiology**
* **Fibrin Degradation Products (FDPs):** 
  * The enzymatic breakdown of the clot by plasmin releases FDPs into the circulation.
  * Increased levels of FDPs in the blood and urine act as a key clinical marker for excess fibrinolytic activity.
* **Disseminated Intravascular Coagulation (DIC):**
  * [[Disseminated Intravascular Coagulopathy|DIC]] is a dangerous, systemic state of consumptive coagulopathy.
  * Because widespread clotting triggers widespread clot breakdown, elevated FDP levels are highly diagnostic of DIC.
* **Pregnancy:**
  * Normal pregnancy is physiologically associated with a decrease in fibrinolytic activity. This is a protective evolutionary mechanism to prevent excessive bleeding during childbirth, though it contributes to a hypercoagulable state in pregnant women. 

**Mnemonic**
To remember the clinical significance of FDPs in tracking clot breakdown:
**FDP** = **F**ibrinolysis **D**estroys **P**lugs (High levels indicate that widespread plugs/clots are being destroyed, which peaks in conditions like DIC).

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
