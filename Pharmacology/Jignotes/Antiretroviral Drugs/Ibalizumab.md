---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1145
---
# Ibalizumab

**Overview and Drug Class**
* Ibalizumab (also noted as Ibalizumab-uiyk) is a specialized antiretroviral drug utilized in the management of [[HIV  AIDS|HIV]].
* It holds a unique pharmacological distinction as the first monoclonal antibody developed and approved for the treatment of HIV-1 infection.

**Mechanism of Action**
* **Target:** Acts directly as a CD4 blocker. 
* **Action:** By binding to the CD4 receptor on the surface of host immune cells, Ibalizumab blocks the attachment and subsequent entry of the [[human immunodeficiency virus]] (HIV) into the susceptible target cells. 

**Route of Administration**
* Unlike many traditional oral antiretroviral agents, Ibalizumab is administered via the intravenous route (IV). 

**Comparison: HIV Entry Inhibitors and Fusion Inhibitors**
For comprehensive board review, it is important to distinguish Ibalizumab from other drugs that prevent HIV entry or fusion. Each medication targets a specific protein on either the host cell or the virus itself. 

| Drug Name | Drug Category | Specific Target | Route of Administration |
| :--- | :--- | :--- | :--- |
| **Ibalizumab** | CD4 blocker | CD4 receptor (Host cell) | Intravenous (IV) |
| **[[Maraviroc]]** | CCR5 antagonist | CCR5 coreceptor (Host cell) | Oral |
| **Fostemsavir** | Attachment inhibitor | Viral glycoprotein 120 (Gp 120) | Oral |
| **[[Enfuvirtide]]** | Fusion inhibitor | Viral glycoprotein 41 (Gp 41) | Subcutaneous (SC) |

> [!warning] Diagram Alert
> A cellular diagram illustrating the HIV attachment and entry phase at the host cell membrane. The drawing should highlight the host CD4 receptor and CCR5 coreceptor, as well as the viral Gp120 and Gp41 glycoproteins. Arrows should indicate the exact blocking sites for Ibalizumab, Maraviroc, Fostemsavir, and Enfuvirtide.

*Mnemonic to remember HIV Entry/Fusion Inhibitors and their targets:*
***"I C**an **M**ake **C**ertain **E**nemies **F**ail"*
1. **I**balizumab = **C**D4 blocker
2. **M**araviroc = **C**CR5 blocker
3. **E**nfuvirtide = **F**usion inhibitor (Blocks Gp41)
4. **F**ostemsavir = Blocks Gp120 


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
