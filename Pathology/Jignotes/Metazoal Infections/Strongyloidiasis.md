---
status: pending
tags: []
subject: Pathology
topic: Metazoal Infections
up: 308
---

# Strongyloidiasis

**Overview**
*   **Causative Organism**: *[[Strongyloides stercoralis]]* is an intestinal parasite that causes infections in humans. 

**Laboratory Diagnosis**
The diagnosis primarily relies on the microscopic identification of the larval forms of the parasite in bodily specimens.

**1. Fecal Examination**
*   **Microscopic Finding**: The larvae of *Strongyloides stercoralis* can be demonstrated during the microscopic evaluation of fecal samples.
*   **Differential Diagnosis**: It is crucial to differentiate this organism from the larvae of a hookworm. When a stool specimen is more than 24 hours old, embryonated hookworm eggs can hatch, releasing free rhabditiform larvae which closely resemble *Strongyloides*. 
*   **Key Differentiating Feature**: The buccal cavity of the hookworm larva is distinctly longer than the buccal cavity of the *Strongyloides stercoralis* larva. 

**2. Sputum Examination**
*   **Cytological Evaluation**: Although primarily an intestinal infection, the larvae of *Strongyloides* can occasionally migrate through the respiratory tract and be identified during the cytological examination of sputum.
*   **Other Parasites in Sputum**: Along with *Strongyloides*, the larvae of *Ascaris* and hookworm can also sometimes be found in sputum samples.

> [!warning] Diagram Alert
> Microscopic comparison showing the difference in buccal cavity length between a Strongyloides stercoralis larva and a hookworm rhabditiform larva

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
