---
status: pending
tags: []
subject: Physiology
topic: Blood Groups And Blood Transfusion
up: 446
---

# Landsteiner’s Law

### Definition of Landsteiner's Law

Landsteiner's law forms the physiological basis of [[blood grouping]] and the core principles of safe [[Cross Matching and Principles of Blood Transfusion|blood transfusion]]. It describes the natural distribution of [[blood group antigens]] (agglutinogens) on the surface of the red blood cell and the corresponding [[antibodies]] (agglutinins) in the plasma. 

The law is traditionally stated in two parts:
1. **First Part:** If a specific blood group antigen is present on the surface of the red blood cell, the corresponding [[antibody]] must be absent in the plasma.
2. **Second Part:** If a specific blood group antigen is absent on the surface of the red blood cell, the corresponding antibody may (or may not) be present in the plasma.

> [!warning] Diagram Alert
> flowchart showing the relationship between red blood cell antigens and plasma antibodies according to landsteiners law

### Application in the ABO Blood Group System

The [[ABO Blood Group System|ABO system]] is the most critical blood group system in [[Transfusion#Transfusion Medicine|transfusion medicine]] because its antigens are highly immunogenic and it strictly follows both parts of Landsteiner's law. 

Individuals produce natural antibodies against the A or B antigens they lack. This relationship is illustrated below:

| Blood Group | [[Antigen]] on RBC Surface | Antibody in Plasma | Adherence to Landsteiner's Law |
| :--- | :--- | :--- | :--- |
| **Group A** | Antigen A | Anti-B | Antigen A is present, so Anti-A is absent. Antigen B is absent, so Anti-B is present. |
| **Group B** | Antigen B | Anti-A | Antigen B is present, so Anti-B is absent. Antigen A is absent, so Anti-A is present. |
| **Group AB** | Antigens A and B | None | Both antigens are present, so both antibodies are absent. |
| **Group O** | None | Anti-A and Anti-B | Both antigens are absent, so both antibodies are present. |

*Note: Group AB is the universal recipient and Group O is the universal donor based on this exact principle of antigen-antibody distribution*.

### Exceptions and Limitations (The Rh System)

While the ABO system strictly follows both parts of the law, other blood groups do not naturally follow the *second* part of the law. 

The Rh system strictly obeys the first part of the law but acts as an exception to the second half:
*   **First Part Holds True:** An individual with the D antigen (Rh-positive) will *never* naturally have anti-D antibodies in their plasma. 
*   **Second Part Exception:** An individual lacking the D antigen (Rh-negative) does *not* naturally possess anti-D antibodies in their plasma. These antibodies are only produced through acquired immunity if the individual is exposed to Rh-positive blood (e.g., via mismatched blood transfusion or during pregnancy with an Rh-positive fetus, leading to [[erythroblastosis fetalis]]).

### Physiological Basis and Significance

*   **Prevention of Auto-agglutination:** The strict absence of corresponding antibodies when an antigen is present on the red blood cell prevents the immune system from attacking the body's own cells, averting fatal intravascular hemolysis.
*   **Transfusion Compatibility:** Because antibodies are naturally present for missing ABO antigens, [[Cross Matching and Principles of Blood Transfusion#Cross-Matching|cross-matching]] must be performed prior to any blood transfusion to prevent acute hemolytic transfusion reactions. In major cross-matching, the cells of the donor are matched against the plasma of the recipient to ensure compatibility. 

> **Mnemonic for Landsteiner's Law:** 
> **P.A.A.A.** -> **P**resent **A**ntigen = **A**bsent **A**ntibody. 
> *If you HAVE the tag (Antigen), you DON'T pack the weapon (Antibody).*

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
