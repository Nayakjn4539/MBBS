---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1133
---

# Delavirdine

*   **Drug Class:** Non-Nucleoside Reverse Transcriptase Inhibitor (NNRTI)
*   **Chemical Structure:** Bisheteroarylpiperazine derivative
*   **Target:** HIV-1 [[reverse transcriptase]]

#### Mechanism of Action
*   **Direct Inhibition:** Like other NNRTIs, delavirdine binds directly to a nonessential site that is distant from the catalytic active site of the reverse transcriptase enzyme. 
*   **Conformational Change:** This binding induces a conformational change in the enzyme that results in the direct inhibition of [[Hepatitis B#Viral Replication|viral replication]].
*   *Note:* Unlike nucleoside/nucleotide analogues, delavirdine does **not** require intracellular activation or phosphorylation by cellular enzymes to exert its effect.

#### Clinical Usage and Current Status
*   **Indication:** Historically developed and utilized as part of combination antiretroviral therapy for the treatment of HIV-1 infection.
*   **Current Status:** It is now **rarely used** in modern clinical practice.
*   **Reasons for Disuse:**
    1.  **Inconvenient Dosing:** Delavirdine requires highly inconvenient **thrice-daily dosing**, making it far less favorable compared to other NNRTIs that offer once-daily dosing.
    2.  **Inferior Efficacy:** It possesses inferior antiviral efficacy compared to other available agents in the same drug class.
    3.  **Toxicity:** It exhibits a higher toxicity profile compared to modern antiretroviral regimens.

#### Adverse Effects and Disadvantages
As a member of the NNRTI class, delavirdine shares several class-wide disadvantages and toxicities:
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]]:** There is a high incidence of hypersensitivity reactions associated with this class, most notably manifesting as a skin rash.
*   **[[Drug interactions]]:** NNRTIs have significant potential for drug-drug interactions due to their extensive involvement with the hepatic cytochrome P450 system.
*   **Cross-resistance:** The development of resistance to one NNRTI generally confers cross-resistance to other agents within the same class.

> [!warning] Diagram Alert
> Diagram showing the HIV life cycle, specifically highlighting the binding of an NNRTI like Delavirdine to the allosteric site of the reverse transcriptase enzyme, blocking the conversion of viral RNA to proviral DNA

#### Mnemonic for Delavirdine's Clinical Decline
**DELA**
*   **D**osing is frequent (thrice-daily)
*   **E**fficacy is inferior
*   **L**ots of toxicity
*   **A**voided in modern HIV-1 therapy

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
