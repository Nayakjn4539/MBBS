---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 714
---

# Prasugrel

I must note that the provided sources do not contain any specific information regarding the drug prasugrel. Therefore, the detailed overview of prasugrel provided below is drawn from outside of your sources, and you may want to independently verify that information. However, the sources do discuss related medications in the exact same pharmacological class, which I have integrated for context where relevant. 

### Prasugrel Overview
*(Note: While the query context mentions "Anticoagulants," prasugrel is clinically classified as an antiplatelet agent. Anticoagulants target the coagulation cascade, whereas antiplatelets like prasugrel prevent platelets from clumping together in arterial thrombosis.)*

**1. Mechanism of Action**
Prasugrel belongs to the thienopyridine class of antiplatelet medications. Like its older counterparts clopidogrel and ticlopidine, it acts as an adenosine diphosphate (ADP) receptor antagonist. Specifically, the active metabolite of prasugrel irreversibly binds to the P2Y12 class of ADP receptors on the platelet membrane. By blocking these receptors, it prevents ADP-mediated activation of the GPIIb/IIIa receptor complex, which is necessary for platelets to cross-link and aggregate. Because the binding is irreversible, the affected platelets are inhibited for the remainder of their lifespan (typically 7-10 days). 

The sources note that other newer drugs, such as ticagrelor and cangrelor, also target the P2Y12 receptor but act as reversible negative allosteric modulators rather than irreversible binders.

**2. Pharmacokinetics and Metabolism**
Prasugrel is a prodrug that requires rapid hydrolysis by intestinal esterases followed by a single CYP450-dependent step in the liver to become an active metabolite. 
*   **Advantage over Clopidogrel:** The sources highlight that clopidogrel requires a complex, two-step bioactivation process in the liver heavily dependent on the CYP2C19 enzyme. Genetic polymorphisms in CYP2C19 can lead to clopidogrel failure and subsequent cardiovascular events like stent thrombosis. Prasugrel is metabolized much more efficiently and is not significantly affected by CYP2C19 mutations, resulting in a faster, more potent, and more predictable inhibition of platelets compared to clopidogrel.

**3. Clinical Indications**
Prasugrel is indicated for the reduction of thrombotic cardiovascular events (including stent thrombosis) in patients with Acute Coronary Syndrome (ACS) who are to be managed with percutaneous coronary intervention (PCI). This includes patients presenting with:
*   Unstable angina (UA)
*   Non-ST-elevation myocardial infarction (NSTEMI)
*   ST-elevation myocardial infarction (STEMI)

While the sources mention that aspirin and clopidogrel are standard daily therapies for ischemic heart disease, prasugrel is specifically reserved for ACS patients whose coronary anatomy has been defined and who are proceeding to stenting (PCI). 

**4. Adverse Effects and Contraindications**
Because of its high potency, prasugrel's most significant adverse effect is bleeding.
*   **Bleeding Risk:** Prasugrel has a notably higher risk of major, minor, and fatal bleeding compared to clopidogrel.
*   **Absolute Contraindications:** It is strictly contraindicated in patients with a history of transient ischemic attack (TIA) or stroke, as it significantly increases the risk of intracranial hemorrhage in this population. It is also contraindicated in patients with active pathological bleeding (such as a bleeding peptic ulcer).
*   **Special Precautions:** It is generally not recommended for patients who are 75 years of age or older, or those weighing less than 60 kg, because these groups have an unacceptably high risk of bleeding complications unless no other alternative is available. 
*   **Thrombotic Thrombocytopenic Purpura (TTP):** Like other thienopyridines, prasugrel carries a rare but severe risk of causing TTP.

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
