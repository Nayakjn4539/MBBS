---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 233
---

# Cryptococcosis

**Etiology**
*   The primary causative organisms are [[Cryptococcus neoformans]] and [[Cryptococcus gattii]].

**Risk Factors**
*   **[[Acquired Immunodeficiency Syndrome|Immunodeficiency]]:** It is primarily an opportunistic infection that occurs in immunocompromised children, particularly those with [[HIV  AIDS\|HIV infection]] and a severe depression of Antiretroviral Drugs.
*   **Genetic Susceptibility:** Children with Mendelian susceptibility to mycobacterial disease (MSMD) are at an increased risk for infections with intracellular organisms, including Cryptococcus.

**Clinical Manifestations**
*   **Central Nervous System:** It can present as [[cryptococcal meningitis]], which is a rare mycotic form of meningitis. 
*   **Respiratory System:** Pulmonary cryptococcosis usually presents as part of a disseminated disease in immunocompromised children. Isolated pulmonary cryptococcosis is uncommonly seen.

**Management**
*   **Antifungal Therapy:** For cryptococcal meningitis in children with [[HIV  AIDS|HIV]], the recommended treatment is liposomal Amphotericin B administered at a dose of 6 mg/kg/day intravenously every 24 hours.
*   **Timing of ART:** In HIV-infected patients presenting with an active opportunistic infection like cryptococcal meningitis, the invasive fungal disease must be treated first. Antiretroviral therapy (ART) should be started only when the patient is stabilized or after the treatment for the opportunistic infection is completed.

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
