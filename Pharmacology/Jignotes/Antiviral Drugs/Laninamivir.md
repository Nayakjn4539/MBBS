---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1100
---

# Laninamivir

Information regarding the antiviral drug laninamivir is not found in the provided sources. I will provide details about this medication using information from outside of the given sources, which you may want to independently verify.

**Laninamivir** (typically formulated as the prodrug laninamivir octanoate) is an antiviral medication used to treat and prevent influenza A and B. 

### Mechanism of Action
Laninamivir belongs to the neuraminidase inhibitor class of antivirals. It works by binding to the neuraminidase enzyme on the surface of the influenza virus, blocking the cleavage of sialic acid residues. This prevents newly formed viral particles from detaching from infected host cells, effectively halting the spread of the infection throughout the respiratory tract.

### Administration and Pharmacokinetics
The most distinguishing feature of laninamivir is its long-acting nature. It is administered as a single-dose dry powder inhalation. Once delivered directly to the lungs, the prodrug is slowly hydrolyzed to its active form, maintaining effective antiviral concentrations in the respiratory tract for an extended duration. This allows a single inhaled dose to serve as a complete treatment course, significantly improving patient adherence compared to multi-day regimens.

### Clinical Use
It is approved for both the treatment of acute uncomplicated influenza and for post-exposure prophylaxis. It is predominantly approved and used in Japan (marketed under the brand name Inavir) for both adult and pediatric populations.

### Related Anti-Influenza Drugs (Included in the Sources)
While laninamivir is absent, the sources extensively discuss other major agents used in the management of influenza:
*   **Neuraminidase Inhibitors:** The sources detail **oseltamivir** (an oral prodrug effective against influenza A, including H1N1 and H5N1, and influenza B), **zanamivir** (an inhaled powder reserved for oseltamivir-resistant cases, or for use in severely immunocompromised patients), and **peramivir** (a single-dose intravenous treatment used for acute uncomplicated influenza).
*   **Cap-Dependent Endonuclease Inhibitors:** **Baloxavir marboxil** is a single-dose oral medication that blocks the initiation of viral mRNA synthesis, demonstrating efficacy against both influenza A and B. 
*   **Adamantane Antivirals:** Older drugs such as **amantadine** and **rimantadine** inhibit the viral M2 ion channel to prevent viral uncoating, but their use has sharply declined due to widespread resistance in modern influenza strains.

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
