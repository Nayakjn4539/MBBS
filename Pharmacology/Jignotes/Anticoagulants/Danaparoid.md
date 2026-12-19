---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 683
---

# Danaparoid

The provided sources do not contain any information about the anticoagulant danaparoid. However, I can provide a comprehensive overview of this medication based on external medical knowledge. Please note that this information is not from your sources, and you may want to independently verify it.

**Overview of Danaparoid**
Danaparoid (often known by its brand name Orgaran) is an indirect anticoagulant and a member of the heparinoid class. It is utilized primarily in highly specific clinical scenarios where traditional heparin products are contraindicated.

**Class and Composition**
Unlike standard unfractionated heparin (UFH) or low-molecular-weight heparins (LMWH) which contain heparin fragments, danaparoid is a distinctly different mixture of low-molecular-weight sulfated glycosaminoglycans. It is extracted from porcine intestinal mucosa and consists of:
*   Heparan sulfate (approximately 84%)
*   Dermatan sulfate (approximately 12%)
*   Chondroitin sulfate (approximately 4%)

**Mechanism of Action**
Danaparoid exerts its anticoagulant effect by acting as an indirect Factor Xa inhibitor. 
*   It binds to the endogenous anticoagulant protein antithrombin (AT), inducing a conformational change that dramatically accelerates antithrombin's ability to inactivate Factor Xa in the coagulation cascade.
*   Because the glycosaminoglycan chains in danaparoid are generally too short to physically bridge antithrombin and thrombin (Factor IIa) together, it has minimal activity against thrombin. 
*   This results in a highly selective anti-Xa activity, with an anti-Xa to anti-IIa ratio greater than 20:1 (much higher than that of standard heparin).

**Clinical Indications**
The primary indication for danaparoid is the management of Heparin-Induced Thrombocytopenia (HIT). Because danaparoid lacks heparin fragments, it exhibits a very low rate of cross-reactivity (typically less than 10%) with the platelet-activating IgG antibodies that cause HIT. It is used both for the prophylaxis of deep vein thrombosis (DVT) in patients with a history of HIT, and for the acute treatment of thrombosis in patients with active HIT.

**Pharmacokinetics (ADME)**
*   **Absorption:** Danaparoid has excellent bioavailability (approaching 100%) when administered via subcutaneous injection. It can also be given via intravenous infusion for acute therapeutic anticoagulation.
*   **Distribution:** It is primarily restricted to the intravascular compartment.
*   **Metabolism & Excretion:** The drug does not undergo significant hepatic metabolism and is primarily eliminated unchanged by the kidneys. 
*   **Half-Life:** The half-life of its anti-Xa activity is remarkably long, lasting approximately 24 hours in patients with normal kidney function. 

**Adverse Effects and Clinical Considerations**
*   **Bleeding:** As with all anticoagulants, the primary adverse effect is hemorrhage.
*   **Lack of Antidote:** There is no specific reversal agent for danaparoid. Protamine sulfate, which is routinely used to rapidly reverse unfractionated heparin, only partially neutralizes the anti-IIa activity of danaparoid and has no effect on its anti-Xa activity. 
*   **Renal Impairment:** Because it is renally cleared and has a long baseline half-life, danaparoid can dangerously accumulate in patients with renal failure. It must be used with extreme caution (or avoided entirely) in this population, and close monitoring of anti-Xa levels is strictly required if it is used.
*   **Cross-Reactivity:** Although rare, cross-reactivity with HIT antibodies can occur, so platelet counts must still be monitored when initiating therapy in a patient with HIT.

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
