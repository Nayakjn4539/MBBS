---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 996
---
# Tedizolid

**Tedizolid** is a novel, second-generation antimicrobial agent belonging to the **oxazolidinone** class of antibiotics. It was approved by the US-FDA in 2014 and is utilized primarily for managing resistant gram-positive bacterial infections.

#### Mechanism of Action
*   **Target Site:** Like other oxazolidinones, tedizolid acts as a protein synthesis inhibitor.
*   **Binding:** It binds specifically to the **23S ribosomal RNA** of the 50S bacterial ribosomal subunit.
*   **Effect:** This binding prevents the formation of the functional 70S initiation complex, thereby halting bacterial protein synthesis and inhibiting bacterial growth.

> [!warning] Diagram Alert
> Flowchart depicting the mechanism of action of oxazolidinones binding to the 23S ribosomal RNA and preventing the formation of the 70S initiation complex

#### Antimicrobial Spectrum
Tedizolid is active **only** against gram-positive bacteria. It exerts a highly potent inhibitory effect (4 to 8-fold more potent than [[linezolid]]) against a broad range of pathogens:
*   *[[Staphylococcus aureus]]*, including **Methicillin-resistant Staphylococcus aureus** (MRSA) and some linezolid-resistant phenotypes.
*   *Enterococcus* species, including **Vancomycin-resistant enterococci** (VRE).
*   *Streptococcus* species.
*   *[[Mycobacterium tuberculosis]]*: Exhibits high efficacy in the treatment of multidrug-resistant tuberculosis ([[National Tuberculosis Elimination Program\|MDR-TB]]).

#### Clinical Indications
*   **Acute Bacterial Skin and Skin Structure Infections (ABSSSI):** Highly effective in the treatment of acute skin and soft tissue infections caused by susceptible gram-positive organisms, including [[Staphylococcal infections|MRSA]].
*   **Nosocomial Pneumonia:** Successfully utilized to treat **Hospital-Acquired Pneumonia** (HAP) and **Ventilator-Associated Pneumonia** (VAP) caused by gram-positive bacteria.
*   **[[Tuberculosis]]:** Considered highly efficacious for treating [[National Tuberculosis Elimination Program|TB]], similar to linezolid. 

#### Pharmacokinetics
*   **Prodrug Formulation:** Administered as an inactive phosphate salt (prodrug), which is rapidly converted into the free, active tedizolid by host endogenous phosphatases.
*   **Absorption:** High oral bioavailability of approximately 90%, allowing seamless switching from intravenous (i.v.) to oral therapy.
*   **Metabolism & Excretion:** Primarily metabolized by the liver into an inactive sulfate conjugate and excreted in the feces. It has a biological half-life ($t_{1/2}$) of roughly 12 hours.
*   **Dose Adjustments:** **No dose adjustment** is required in patients with hepatic disease or renal disease.

#### Dosage & Administration
*   The standard dose is **200 mg once daily** (either oral or i.v.) for a short duration of **6 days** for acute skin and soft tissue infections.

#### Adverse Effects & Toxicity
Tedizolid exhibits a more favorable safety profile compared to its predecessor, linezolid. 
*   **Haematological disorders:** It has a significantly lower potential for causing bone marrow suppression (e.g., [[Drug Induced Thrombocytopenia\|thrombocytopenia]], [[neutropenia]], [[Definition and Classification of Anemia|anaemia]]).
*   **Neurological Effects:** Lower risk of inducing [[Inherited Peripheral Neuropathy|peripheral neuropathy]] or [[optic neuritis]].
*   **Drug Interactions:** It is a weak **monoamine oxidase inhibitor** (MAO inhibitor). While clinical drug interactions leading to serotonin syndrome have not been prominently reported, caution is theoretically advised when co-administered with serotonergic agents like [[Selective serotonin reuptake inhibitors]] (SSRIs).

#### Comparison: Tedizolid vs. Linezolid

| Feature | Linezolid | Tedizolid |
| :--- | :--- | :--- |
| **Potency against Gram-positives** | Standard | 4-8 times more potent |
| **Daily Dosing** | 600 mg twice daily | 200 mg once daily |
| **Treatment Duration (SSTI)** | 10-14 days | 6 days |
| **Haematological Toxicity** | Higher risk (with prolonged use) | Lower potential |
| **Neuropathy Risk** | Moderate to High (with prolonged use) | Lower potential |

---
**Mnemonic:** 
To remember the key features of **TEDIZOLID**, think of **TED**:
*   **T** - **T**wenty-three S (**23S ribosomal RNA**) inhibitor.
*   **E** - **E**xtremely potent (4-8x more than linezolid) against MRSA & VRE.
*   **D** - **D**aily dosing (Once a day for 6 days).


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
