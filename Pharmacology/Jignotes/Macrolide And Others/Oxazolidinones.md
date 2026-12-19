---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 995
---
# Oxazolidinones

**Overview**
Oxazolidinones are a synthetic class of antimicrobial agents known for their potent activity against resistant Gram-positive bacteria and Mycobacteria. The main drugs in this class are [[Linezolid]] and the newer agent [[Tedizolid]].

**Mechanism of Action**
* Inhibits bacterial protein synthesis by binding to the 23S ribosomal RNA of the 50S ribosomal subunit.
* Prevents the formation of the functional 70S initiation complex, a unique mechanism that minimizes cross-resistance with other protein synthesis inhibitors.
* Generally bacteriostatic against most organisms, but can be bactericidal against some strains like Streptococci.

**Spectrum of Activity**
Primarily active against Gram-positive bacteria, particularly those resistant to other antibiotic classes:
* Methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections|MRSA]]).
* Vancomycin-resistant Enterococci (VRE).
* Penicillin-resistant Streptococci.
* [[Mycobacterium tuberculosis]], including multi-drug resistant strains.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of oxazolidinones binding to the 50S subunit and blocking the 70S initiation complex formation

---

### Individual Agents

#### 1. Linezolid
Linezolid was the first drug in this class to be approved and is a critical agent for treating severe Gram-positive infections.

**Pharmacokinetics:**
* **Absorption**: Exhibits 100% oral bioavailability, meaning oral and intravenous (IV) doses are identical.
* **Renal adjustments**: No dose reduction is required in renal dysfunction.
* **Dialysis**: Should be administered after dialysis because it is removed in the dialysate.

**Adverse Effects and Toxicity:**
* **Gastrointestinal**: Mild abdominal pain, nausea, diarrhea, and taste disturbances.
* **Hematological Toxicity**: Bone marrow suppression leading to [[Drug Induced Thrombocytopenia\|thrombocytopenia]], [[neutropenia]], and [[Definition and Classification of Anemia|anemia]]. This is usually mild and reversible but requires monitoring, especially when used for > 2 weeks.
* **Neurological & Mitochondrial Toxicity**: Optic neuropathy, [[Inherited Peripheral Neuropathy\|peripheral neuropathy]], and [[Metabolic Acidosis|lactic acidosis]] can occur with prolonged courses (> 4 weeks). These are driven by mitochondrial toxicity.
* **Drug Interactions**: Acts as a weak, reversible monoamine oxidase inhibitor (MAOI). Co-administration with serotonergic drugs like [[selective serotonin reuptake inhibitors]] (SSRIs) carries the risk of precipitating a fatal serotonin syndrome.

> **Mnemonic for Linezolid Side Effects:** **"Bone Marrow"**
> * **B**one marrow suppression (monitor platelets!)
> * **M**AO inhibitor (watch out for serotonin syndrome)
> * **M**itochondrial toxicity (lactic acidosis, optic/peripheral neuritis)

#### 2. Tedizolid
Tedizolid is a newer oxazolidinone approved for acute skin and soft tissue infections caused by Gram-positive bacteria, including MRSA.

**Key Advantages over Linezolid:**
* **Potency**: It exerts a stronger inhibitory effect—4 to 8 times more potent than linezolid against Staphylococci, Enterococci, and Streptococci.
* **Formulation**: Administered as an inactive phosphate salt (prodrug), which is converted to the active free drug by host phosphatases.
* **Dosing**: High oral bioavailability (~90%) with a half-life of 12 hours, allowing for convenient **once-daily dosing**.
* **Metabolism**: Excreted by the liver as a sulfate conjugate; no dose adjustments are needed for hepatic disease or renal disease.
* **Safety Profile**: Better tolerated than linezolid, with a lower potential for hematological toxicity and [[Demyelinating Neuropathies|neuropathy]]. It remains a weak MAOI, though clinically significant interactions are less clearly established.
* **Additional Uses**: Has been successfully used to treat hospital-acquired pneumonia (HAP) and ventilator-associated pneumonia (VAP) caused by Gram-positive bacteria.

#### 3. Sutezolid
* Currently in the development pipeline.
* Specifically being researched as an alternative for [[tuberculosis]] to avoid the long-term mitochondrial toxicities (bone marrow suppression, neuropathies) seen with extended linezolid therapy.

---

### Role in Tuberculosis Treatment
Oxazolidinones have emerged as powerful agents in the fight against resistant TB.
* Linezolid is classified by the WHO as a **Group A drug** (standard of care) for multidrug-resistant tuberculosis ([[National Tuberculosis Elimination Program\|MDR-TB]]).
* It is also a required component of a novel FDA-approved, 6-month, three-drug regimen (alongside pretomanid and bedaquiline) for patients with extensively drug-resistant tuberculosis ([[National Tuberculosis Elimination Program|XDR-TB]]).
* The limiting factor for linezolid in TB is its toxicity profile over the long treatment courses required, which drives the development of safer analogues like sutezolid.

### Comparison of Key Oxazolidinones

| Feature | Linezolid | Tedizolid |
| :--- | :--- | :--- |
| **Administration** | Oral, IV | Oral, IV |
| **Bioavailability** | 100% | ~90% |
| **Dosing Frequency** | Twice daily (BID) | Once daily (OD) |
| **Prodrug** | No | Yes (phosphate salt) |
| **Potency against Gram-positives** | High | 4-8x higher than Linezolid |
| **Primary Toxicities** | Myelosuppression, Neuropathy | Better tolerated; lower incidence of toxicities |
| **Drug Interactions** | Weak MAOI (serotonin syndrome risk) | Weak MAOI (interaction potential under evaluation) |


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
